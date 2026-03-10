#!/usr/bin/env python3
"""
Developer Toolkit - 开发者工具集

功能：
- 代码格式化
- 代码统计
- 生成README模板
- Git快速操作
- 项目脚手架
"""

import argparse
import os
import re
import sys
from pathlib import Path
from datetime import datetime
from collections import defaultdict


class DeveloperToolkit:
    """开发者工具集核心类"""

    def count_lines(self, directory, exclude_dirs=None, exclude_files=None):
        """统计代码行数"""
        if exclude_dirs is None:
            exclude_dirs = ['.git', '__pycache__', 'node_modules', 'venv', 'env', '.venv']
        if exclude_files is None:
            exclude_files = ['.pyc', '.log', '.gitignore']

        stats = defaultdict(lambda: {'files': 0, 'lines': 0, 'blank': 0, 'comments': 0})

        total_files = 0
        total_lines = 0

        for root, dirs, files in os.walk(directory):
            # 排除目录
            dirs[:] = [d for d in dirs if d not in exclude_dirs]

            for file in files:
                filepath = Path(root) / file

                # 排除文件
                if any(file.endswith(ext) for ext in exclude_files):
                    continue

                # 获取文件扩展名
                ext = filepath.suffix.lower()
                if not ext or ext not in ['.py', '.js', '.ts', '.java', '.cpp', '.c', '.h', '.go', '.rs']:
                    continue

                try:
                    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()

                    file_stats = {
                        'files': 1,
                        'lines': len(lines),
                        'blank': 0,
                        'comments': 0
                    }

                    for line in lines:
                        stripped = line.strip()
                        if not stripped:
                            file_stats['blank'] += 1
                        elif stripped.startswith('#') or stripped.startswith('//') or stripped.startswith('/*'):
                            file_stats['comments'] += 1

                    stats[ext] = {
                        'files': stats[ext]['files'] + 1,
                        'lines': stats[ext]['lines'] + file_stats['lines'],
                        'blank': stats[ext]['blank'] + file_stats['blank'],
                        'comments': stats[ext]['comments'] + file_stats['comments']
                    }

                    total_files += 1
                    total_lines += file_stats['lines']

                except Exception:
                    continue

        print("\n" + "=" * 60)
        print("📊 代码统计")
        print("=" * 60)

        print(f"\n总计: {total_files} 个文件, {total_lines:,} 行代码\n")

        for ext, data in sorted(stats.items(), key=lambda x: x[1]['lines'], reverse=True):
            code_lines = data['lines'] - data['blank'] - data['comments']
            percentage = (data['lines'] / total_lines * 100) if total_lines else 0
            print(f"{ext:10} 文件: {data['files']:3}  "
                  f"代码: {code_lines:5,}  "
                  f"注释: {data['comments']:4}  "
                  f"空白: {data['blank']:4}  "
                  f"总计: {data['lines']:6,}  "
                  f"({percentage:5.1f}%)")

        return stats

    def generate_readme(self, project_name, project_type='python'):
        """生成README模板"""
        templates = {
            'python': self._python_readme,
            'javascript': self._javascript_readme,
            'web': self._web_readme,
            'cli': self._cli_readme,
        }

        template_func = templates.get(project_type, self._generic_readme)
        readme = template_func(project_name)

        print(f"\n✅ 已生成 README.md 模板")
        print(f"📝 项目名称: {project_name}")
        print(f"📦 项目类型: {project_type}")

        return readme

    def _python_readme(self, project_name):
        return f"""# {project_name}

[简要描述项目]

## 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/{project_name.lower().replace(' ', '-')}.git
cd {project_name.lower().replace(' ', '-')}

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\\Scripts\\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

## 使用

```python
# 示例代码
from {project_name.lower().replace(' ', '_')} import main

main()
```

## 功能

- [ ] 功能1
- [ ] 功能2
- [ ] 功能3

## 要求

- Python 3.8+

## 开发

```bash
# 运行测试
pytest

# 代码格式化
black .
flake8 .
```

## 贡献

欢迎贡献！请fork并提交pull request。

## 许可证

MIT License

## 作者

Your Name
"""

    def _javascript_readme(self, project_name):
        return f"""# {project_name}

[简要描述项目]

## 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/{project_name.lower().replace(' ', '-')}.git
cd {project_name.lower().replace(' ', '-')}

# 安装依赖
npm install
```

## 使用

```bash
# 开发模式
npm run dev

# 构建
npm run build

# 测试
npm test
```

## 功能

- [ ] 功能1
- [ ] 功能2
- [ ] 功能3

## 技术栈

- JavaScript/TypeScript
- Node.js

## 贡献

欢迎贡献！请fork并提交pull request。

## 许可证

MIT License

## 作者

Your Name
"""

    def _web_readme(self, project_name):
        return f"""# {project_name}

[简要描述项目]

## 在线演示

[Demo链接]

## 截图

![Screenshot 1](screenshots/screenshot1.png)

## 功能

- [ ] 功能1
- [ ] 功能2
- [ ] 功能3

## 安装

```bash
git clone https://github.com/yourusername/{project_name.lower().replace(' ', '-')}.git
cd {project_name.lower().replace(' ', '-')}

npm install
npm start
```

## 技术栈

- React/Vue/Angular
- Node.js
- 数据库

## 贡献

欢迎贡献！

## 许可证

MIT License

## 作者

Your Name
"""

    def _cli_readme(self, project_name):
        return f"""# {project_name}

[简要描述项目]

## 安装

```bash
# 通过pip安装
pip install {project_name.lower().replace(' ', '-')}

# 或从源码安装
git clone https://github.com/yourusername/{project_name.lower().replace(' ', '-')}.git
cd {project_name.lower().replace(' ', '-')}
pip install -e .
```

## 使用

```bash
# 显示帮助
{project_name.lower().replace(' ', '-')} --help

# 运行命令
{project_name.lower().replace(' ', '-')} command
```

## 功能

- [ ] 功能1
- [ ] 功能2
- [ ] 功能3

## 要求

- Python 3.8+

## 贡献

欢迎贡献！

## 许可证

MIT License

## 作者

Your Name
"""

    def _generic_readme(self, project_name):
        return f"""# {project_name}

[简要描述项目]

## 安装

```bash
git clone https://github.com/yourusername/{project_name.lower().replace(' ', '-')}.git
cd {project_name.lower().replace(' ', '-')}
```

## 使用

[使用说明]

## 功能

- [ ] 功能1
- [ ] 功能2
- [ ] 功能3

## 贡献

欢迎贡献！

## 许可证

MIT License

## 作者

Your Name
"""

    def scaffold_project(self, project_name, project_type='python'):
        """创建项目脚手架"""
        project_dir = Path(project_name)
        project_dir.mkdir(exist_ok=True)

        # 创建基本文件
        (project_dir / 'README.md').write_text(f"# {project_name}\n\n[项目描述]\n")
        (project_dir / '.gitignore').write_text(self._get_gitignore(project_type))
        (project_dir / 'LICENSE').write_text(self._get_license())

        # 根据项目类型创建特定文件
        if project_type == 'python':
            (project_dir / 'main.py').write_text("#!/usr/bin/env python3\n# -*- coding: utf-8 -*-\n\ndef main():\n    pass\n\nif __name__ == '__main__':\n    main()\n")
            (project_dir / 'requirements.txt').write_text("# Dependencies\n")
            (project_dir / 'tests').mkdir(exist_ok=True)
            (project_dir / 'tests' / '__init__.py').write_text("")
            (project_dir / 'tests' / 'test_main.py').write_text("import unittest\n\nclass TestMain(unittest.TestCase):\n    pass\n\nif __name__ == '__main__':\n    unittest.main()\n")

        elif project_type == 'javascript':
            (project_dir / 'package.json').write_text(self._get_package_json(project_name))
            (project_dir / 'index.js').write_text("// Main entry point\n\nconsole.log('Hello, World!');\n")
            (project_dir / 'src').mkdir(exist_ok=True)

        print(f"\n✅ 已创建项目脚手架")
        print(f"📁 项目目录: {project_dir.absolute()}")
        print(f"📦 项目类型: {project_type}")

        return True

    def _get_gitignore(self, project_type):
        if project_type == 'python':
            return """__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

venv/
ENV/
env/
.venv

.pytest_cache/
.coverage
htmlcov/
"""
        elif project_type == 'javascript':
            return """node_modules/
dist/
build/
.env
.env.local
.DS_Store
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
"""
        else:
            return """node_modules/
dist/
.env
"""

    def _get_license(self):
        return """MIT License

Copyright (c) {year} Your Name

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
""".format(year=datetime.now().year)

    def _get_package_json(self, project_name):
        return f"""{{
  "name": "{project_name.lower().replace(' ', '-')}",
  "version": "1.0.0",
  "description": "[项目描述]",
  "main": "index.js",
  "scripts": {{
    "start": "node index.js",
    "dev": "nodemon index.js",
    "test": "echo \\"Error: no test specified\\" && exit 1"
  }},
  "keywords": [],
  "author": "",
  "license": "MIT"
}}
"""


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="Developer Toolkit - 开发者工具集",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s count .                          # 统计当前目录代码
  %(prog)s readme MyProject --type python     # 生成README模板
  %(prog)s scaffold MyProject --type python  # 创建项目脚手架
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # count命令
    count_parser = subparsers.add_parser('count', help='统计代码行数')
    count_parser.add_argument('directory', nargs='?', default='.', help='目录路径')

    # readme命令
    readme_parser = subparsers.add_parser('readme', help='生成README模板')
    readme_parser.add_argument('project_name', help='项目名称')
    readme_parser.add_argument('--type', '-t', default='python',
                             choices=['python', 'javascript', 'web', 'cli', 'generic'],
                             help='项目类型')

    # scaffold命令
    scaffold_parser = subparsers.add_parser('scaffold', help='创建项目脚手架')
    scaffold_parser.add_argument('project_name', help='项目名称')
    scaffold_parser.add_argument('--type', '-t', default='python',
                              choices=['python', 'javascript'],
                              help='项目类型')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    toolkit = DeveloperToolkit()

    # 执行命令
    if args.command == 'count':
        toolkit.count_lines(args.directory)

    elif args.command == 'readme':
        readme = toolkit.generate_readme(args.project_name, args.type)
        output_file = f"{args.project_name.lower().replace(' ', '-')}-README.md"
        Path(output_file).write_text(readme)
        print(f"📁 已保存到: {output_file}")

    elif args.command == 'scaffold':
        toolkit.scaffold_project(args.project_name, args.type)

    return 0


if __name__ == '__main__':
    sys.exit(main())
