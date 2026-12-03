"""Build small plain-text copies of the docs for chat agents. Run after editing any doc: python build_ai.py"""
import glob
import os
import re

BASE = 'https://anime5hka.github.io/infomatrix_info/'
LIMIT = 11000  # characters per file: chat web tools cut long pages
SECTIONS = [  # slug, English card, English appendix, human doc stem
    ('01-ai-solutions', '01_AI_Solutions', 'Appendix_1_AI_Solutions', '01_AI_Solutions'),
    ('02-ai-hackathon-iot', '02_AI_Hackathon_with_IoT', 'Appendix_2_AI_Hackathon_with_IoT', '02_AI_Hackathon_with_IoT'),
    ('03-media', '03_Media_Competition', 'Appendix_8_Media_Competition', '03_Media_Competition'),
    ('04-hardware-control', '04_Hardware_Control', 'Appendix_3_Hardware_Control', '04_Hardware_Control'),
    ('05-science-data', '05_Science_and_Data', 'Appendix_4_Science_and_Data', '05_Science_and_Data'),
    ('06-arduino', '06_Arduino_Hackathon', 'Appendix_7_Arduino_Hackathon', '06_Arduino_Hackathon'),
    ('07-computer-art-ai', '07_Computer_Art_AI', 'Appendix_5_Computer_Art_AI', '07_Computer_Art_AI'),
    ('08-short-movie', '08_Short_Movie', 'Appendix_6_Short_Movie', '08_Short_Movie'),
]


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def clean(text):
    """Drop navigation lines and relative links, which are useless outside GitHub."""
    lines = [l for l in text.split('\n') if not l.startswith(('🌐', '[←'))]
    return re.sub(r'\[([^\]]*)\]\((?!https?:)[^)]*\)', r'\1', '\n'.join(lines)).strip()


def split(text):
    """Split at headings (then paragraphs) into parts of at most LIMIT characters."""
    parts = ['']
    for block in re.split(r'\n(?=## )', text):
        pieces = [block] if len(block) <= LIMIT else re.split(r'\n(?=\n)', block)
        for piece in pieces:
            if parts[-1] and len(parts[-1]) + len(piece) + 1 > LIMIT:
                parts.append('')
            parts[-1] += ('\n' if parts[-1] else '') + piece
    return parts


def main():
    os.makedirs('ai', exist_ok=True)
    for old in glob.glob('ai/*.txt'):
        os.remove(old)

    docs = []  # language, slug, text
    docs.append(('en', '00-general-rules', clean(read('docsforAI/00_General_Rules.md'))))
    for slug, card, appendix, _ in SECTIONS:
        docs.append(('en', slug, clean(read(f'docsforAI/{card}.md') + '\n\n' + read(f'docsforAI/{appendix}.md'))))
    for lang, folder in (('ru', 'docsforHumans'), ('kz', 'docsforHumans_KZ')):
        for slug, stem in [('00-general-rules', '00_General_Rules')] + [(s[0], s[3]) for s in SECTIONS]:
            docs.append((lang, slug, clean(read(f'{folder}/{stem}_{lang.upper()}.md'))))

    titles = {'en': 'English (official wording)', 'ru': 'Русский (пересказ)', 'kz': 'Қазақша (аударма)'}
    index = ['INFOMATRIX-ASIA 2027: all documents as small plain-text files.',
             'Each section file is complete together with the general rules files. English is the official text.']
    last_lang = None
    for lang, slug, text in docs:
        if lang != last_lang:
            index += ['', titles[lang] + ':']
            last_lang = lang
        parts = split(text)
        names = [f'{lang}-{slug}' + (f'-part{i}' if len(parts) > 1 else '') + '.txt' for i in range(1, len(parts) + 1)]
        for i, (name, part) in enumerate(zip(names, parts)):
            head = f'INFOMATRIX-ASIA 2027 | {slug} | {lang} | part {i + 1} of {len(parts)}\nIndex of all files: {BASE}ai/index.txt\n'
            if i + 1 < len(names):
                head += f'Continues in: {BASE}ai/{names[i + 1]}\n'
            write(f'ai/{name}', head + '\n' + part + '\n')
            index.append(f'{BASE}ai/{name}')
    index_text = '\n'.join(index) + '\n'
    write('ai/index.txt', index_text)

    # Put the same list at the top of llms-full.txt, so a truncated read still shows every link.
    marker = '=== END OF FILE LIST ===\n\n'
    full = read('llms-full.txt').split(marker)[-1]
    write('llms-full.txt', 'THIS FILE IS LONG. If your tool cuts it off, open the small files below instead.\n\n'
          + index_text + marker + full)
    print(len(docs), 'documents,', len(glob.glob('ai/*.txt')), 'files')


if __name__ == '__main__':
    main()
