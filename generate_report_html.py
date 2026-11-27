import os
import re

md_path = os.path.join('Docs', 'FINAL_GRADUATION_PROJECT_REPORT_PART_IV.md')
html_path = os.path.join('Docs', 'FINAL_GRADUATION_PROJECT_REPORT_PART_IV.html')

with open(md_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Simple markdown to HTML conversion with rich styling
def md_to_html(md):
    lines = md.split('\n')
    html_lines = []
    in_code = False
    code_lang = ''
    code_buffer = []
    in_table = False
    table_buffer = []

    for line in lines:
        # Code blocks
        if line.startswith('```'):
            if in_code:
                in_code = False
                escaped = '\n'.join(code_buffer).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                html_lines.append(f'<pre><code class="language-{code_lang}">{escaped}</code></pre>')
                code_buffer = []
            else:
                in_code = True
                code_lang = line[3:].strip()
            continue

        if in_code:
            code_buffer.append(line)
            continue

        # Tables
        if '|' in line and not line.startswith('#'):
            if not in_table:
                in_table = True
                table_buffer = [line]
            else:
                table_buffer.append(line)
            continue
        else:
            if in_table:
                in_table = False
                # Process table
                if len(table_buffer) >= 2:
                    t_html = ['<table>']
                    # Header
                    headers = [c.strip() for c in table_buffer[0].split('|')[1:-1]]
                    t_html.append('<thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers) + '</tr></thead>')
                    t_html.append('<tbody>')
                    for row in table_buffer[2:]:
                        cols = [c.strip() for c in row.split('|')[1:-1]]
                        t_html.append('<tr>' + ''.join(f'<td>{c}</td>' for c in cols) + '</tr>')
                    t_html.append('</tbody></table>')
                    html_lines.append('\n'.join(t_html))
                table_buffer = []

        # Images
        img_match = re.match(r'!\[(.*?)\]\((.*?)\)', line.strip())
        if img_match:
            alt, src = img_match.groups()
            html_lines.append(f'<div class="figure-container"><img src="{src}" alt="{alt}" class="report-img"><p class="caption">{alt}</p></div>')
            continue

        # Headings
        if line.startswith('# '):
            html_lines.append(f'<h1>{line[2:].strip()}</h1>')
        elif line.startswith('## '):
            html_lines.append(f'<h2>{line[3:].strip()}</h2>')
        elif line.startswith('### '):
            html_lines.append(f'<h3>{line[4:].strip()}</h3>')
        elif line.startswith('#### '):
            html_lines.append(f'<h4>{line[5:].strip()}</h4>')
        elif line.strip() == '---':
            html_lines.append('<hr>')
        elif line.startswith('- '):
            html_lines.append(f'<li>{line[2:].strip()}</li>')
        elif re.match(r'^\d+\.\s', line):
            text = re.sub(r'^\d+\.\s', '', line).strip()
            html_lines.append(f'<li>{text}</li>')
        elif line.strip():
            # Paragraph formatting
            p = line.strip()
            # bold
            p = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', p)
            # inline code
            p = re.sub(r'`(.*?)`', r'<code>\1</code>', p)
            # italics
            p = re.sub(r'\*(.*?)\*', r'<em>\1</em>', p)
            html_lines.append(f'<p>{p}</p>')

    return '\n'.join(html_lines)

body_content = md_to_html(content)

full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Final Graduation Project Report - Part IV: Implementation and Testing</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Fira+Code:wght@400;500&display=swap');
    
    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      line-height: 1.65;
      color: #1E293B;
      background-color: #F8FAFC;
      margin: 0;
      padding: 0;
    }}
    .document-wrapper {{
      max-width: 960px;
      margin: 40px auto;
      background: #FFFFFF;
      padding: 60px 80px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
      border-radius: 12px;
      border: 1px solid #E2E8F0;
    }}
    h1 {{
      font-size: 28px;
      font-weight: 800;
      color: #0F172A;
      border-bottom: 2px solid #E2E8F0;
      padding-bottom: 12px;
      margin-top: 40px;
    }}
    h2 {{
      font-size: 22px;
      font-weight: 700;
      color: #1E293B;
      margin-top: 36px;
      border-bottom: 1px solid #F1F5F9;
      padding-bottom: 8px;
    }}
    h3 {{
      font-size: 18px;
      font-weight: 600;
      color: #334155;
      margin-top: 24px;
    }}
    h4 {{
      font-size: 15px;
      font-weight: 600;
      color: #475569;
      margin-top: 18px;
    }}
    p {{
      margin: 12px 0;
      color: #334155;
    }}
    strong {{
      color: #0F172A;
    }}
    code {{
      font-family: 'Fira Code', monospace;
      font-size: 13px;
      background: #F1F5F9;
      padding: 2px 6px;
      border-radius: 4px;
      color: #4F46E5;
    }}
    pre {{
      background: #0F172A;
      color: #F8FAFC;
      padding: 18px;
      border-radius: 8px;
      overflow-x: auto;
      font-size: 13px;
      line-height: 1.5;
    }}
    pre code {{
      background: transparent;
      color: #F8FAFC;
      padding: 0;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 20px 0;
      font-size: 13.5px;
    }}
    th, td {{
      padding: 10px 14px;
      border: 1px solid #E2E8F0;
      text-align: left;
    }}
    th {{
      background-color: #F8FAFC;
      font-weight: 600;
      color: #0F172A;
    }}
    tr:nth-child(even) {{
      background-color: #F8FAFC;
    }}
    hr {{
      border: 0;
      height: 1px;
      background: #E2E8F0;
      margin: 30px 0;
    }}
    .figure-container {{
      text-align: center;
      margin: 30px 0;
      padding: 16px;
      background: #F8FAFC;
      border-radius: 10px;
      border: 1px solid #E2E8F0;
    }}
    .report-img {{
      max-width: 100%;
      height: auto;
      border-radius: 6px;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
    }}
    .caption {{
      font-size: 13px;
      font-weight: 500;
      color: #64748B;
      margin-top: 10px;
    }}
    @media print {{
      body {{
        background: #FFFFFF;
      }}
      .document-wrapper {{
        box-shadow: none;
        padding: 0;
        margin: 0;
        max-width: 100%;
        border: none;
      }}
      pre {{
        border: 1px solid #CBD5E1;
      }}
    }}
  </style>
</head>
<body>
  <div class="document-wrapper">
    {body_content}
  </div>
</body>
</html>
"""

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(full_html)

print("Generated HTML report at:", html_path)
