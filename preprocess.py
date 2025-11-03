import os
import argparse
import glob
import pandas as pd
from nlp_pipeline import translate_to_en, clean_text
from tqdm import tqdm

def batch_translate_texts(input_folder, output_csv="data/translated_sample.csv", lang='hi'):
    rows = []
    files = glob.glob(os.path.join(input_folder, '*.txt'))
    for f in tqdm(files):
        with open(f, 'r', encoding='utf-8') as fh:
            txt = fh.read()
            txt = clean_text(txt)
            en = translate_to_en(txt, source_lang=lang)
            rows.append({'file': os.path.basename(f), 'text_orig': txt, 'text_en': en})
    df = pd.DataFrame(rows)
    df.to_csv(output_csv, index=False, encoding='utf-8')
    print("Saved translations to", output_csv)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input_folder', default='data', help='Folder with .txt articles')
    parser.add_argument('--out_csv', default='data/translated_sample.csv')
    parser.add_argument('--lang', default='hi', choices=['hi', 'mr'])
    args = parser.parse_args()
    batch_translate_texts(args.input_folder, output_csv=args.out_csv, lang=args.lang)
