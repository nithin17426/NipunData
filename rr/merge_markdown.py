import pathlib

report = pathlib.Path('complete_analysis_report.md').read_text(encoding='utf-8')
notebook = pathlib.Path('steam_analysis_complete_converted.md').read_text(encoding='utf-8')
combined = report + "\n\n---\n\n# Appendix: Notebook Code & Output\n\n" + notebook
pathlib.Path('merged_full_analysis.md').write_text(combined, encoding='utf-8')
print('Created merged_full_analysis.md')
