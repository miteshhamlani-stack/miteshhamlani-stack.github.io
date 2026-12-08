with open('/Users/Mitesh/apps-portal/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add zero-flash script in head
head_target = '<head>'
head_replacement = '''<head>
    <script>
      (function() {
        try {
          var theme = localStorage.getItem('sbisif-theme') || 'light';
          var textScale = localStorage.getItem('sbisif-text-scale') || '100';
          if (textScale === '112') {
            document.documentElement.style.setProperty('--font-scale', '1.12');
            document.documentElement.classList.add('text-scale-112');
          }
          if (theme === 'dark' || (theme === 'system' && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
            document.documentElement.classList.add('dark');
          } else {
            document.documentElement.classList.remove('dark');
          }
        } catch (e) {}
      })();
    </script>'''

content = content.replace(head_target, head_replacement, 1)

with open('/Users/Mitesh/apps-portal/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Step 1 done")
