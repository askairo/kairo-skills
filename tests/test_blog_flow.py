"""Offline checks for the dialogue-to-Hexo handoff. No external remote or site."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

BLOG = Path(__file__).resolve().parents[1] / 'content/blog'


class BlogFlow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.posts = self.root / 'source/_posts'
        self.posts.mkdir(parents=True)
        (self.root / '_config.yml').touch()
        self.run_cmd('git', 'init', '-b', 'main')
        self.raw = self.root / 'dialogue.txt'
        self.raw.write_text('private sample', encoding='utf-8')
        self.body = self.root / 'edited.md'
        self.body.write_text('经过核对的正文', encoding='utf-8')
        self.args = ['--agent-home', self.root, '--blog-root', self.root, '--category', '工作']
        self.refine = [sys.executable, BLOG / 'dialogue-refine/scripts/refine.py', self.raw,
                       *self.args, '--output-dir', self.root, '--title', '案例', '--tags', '示例', '--summary', '摘要']

    def run_cmd(self, *args, ok=True):
        env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1', GIT_ALLOW_PROTOCOL='file')
        for key in ('GIT_DIR', 'GIT_INDEX_FILE', 'GIT_WORK_TREE', 'GIT_COMMON_DIR'):
            env.pop(key, None)
        result = subprocess.run(args, cwd=self.root, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.assertEqual(result.returncode == 0, ok, result.stdout)
        return result.stdout

    def draft(self):
        self.run_cmd(*self.refine, '--body-file', self.body)
        draft, = self.root.glob('*-refined.md')
        return [sys.executable, BLOG / 'hexo-push/scripts/publish.py', *self.args, '--content-file', draft]

    def test_handoff(self):
        self.run_cmd(*self.refine, ok=False)
        self.run_cmd(*self.refine, '--body-file', self.raw, ok=False)
        self.assertFalse(list(self.root.glob('*-refined.md')))
        publish = self.draft()
        preview = self.run_cmd(*publish, '--dry-run')
        self.assertIn('经过核对的正文', preview)
        self.assertNotIn('private sample', preview)
        self.assertFalse(list(self.posts.iterdir()))
        self.run_cmd(*publish, '--skip-git', '--skip-deploy')
        article, = self.posts.glob('*/*.md')
        text = article.read_text(encoding='utf-8')
        self.assertIn('经过核对的正文', text)
        self.assertEqual(text.count('<!--more-->'), 1)

    def test_ambiguous_sources(self):
        folder = self.posts / '2025'
        folder.mkdir()
        for day in ('01', '02'):
            (folder / f'202501{day}.md').write_text(f'---\ntitle: 案例\nsource: https://example.org/{day}\n---\nOriginal', encoding='utf-8')
        self.run_cmd(*self.draft(), '--skip-git', '--skip-deploy', ok=False)
        self.assertEqual(len(list(folder.glob('*.md'))), 2)

    def test_rejected_commit(self):
        self.run_cmd('git', 'config', 'user.name', 'Test')
        self.run_cmd('git', 'config', 'user.email', 'test@example.invalid')
        self.run_cmd('git', 'commit', '--allow-empty', '-m', 'initial')
        self.run_cmd('git', 'init', '--bare', 'remote.git')
        self.run_cmd('git', 'remote', 'add', 'origin', str(self.root / 'remote.git'))
        self.run_cmd('git', 'config', 'push.default', 'current')
        hook = self.root / '.git/hooks/pre-commit'
        hook.write_text('#!/bin/sh\nexit 1\n', encoding='utf-8')
        hook.chmod(0o755)
        publish = self.draft()
        output = self.run_cmd(*publish, '--skip-deploy', ok=False)
        self.assertIn('git commit failed', output)
        self.assertFalse(self.run_cmd('git', 'ls-remote', 'origin').strip())
        hook.unlink()
        self.run_cmd('git', 'add', '_config.yml')
        self.run_cmd(*publish, '--skip-deploy')
        self.assertIn(self.run_cmd('git', 'rev-parse', 'HEAD').strip(), self.run_cmd('git', 'ls-remote', 'origin'))
        self.assertEqual(self.run_cmd('git', 'diff', '--cached', '--name-only').strip(), '_config.yml')
        self.assertEqual(len(list(self.posts.glob('*/*.md'))), 1)


if __name__ == '__main__':
    unittest.main()
