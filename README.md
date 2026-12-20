# RSA暗号コマンド

## 概要

RSA暗号の鍵生成、暗号化、復号を行う学習用のLinuxコマンドです。

標準入力から文字列または暗号文を受け取り、処理結果を標準出力へ出力します。
鍵生成時の通知やエラーメッセージは標準エラー出力へ出力します。

## 動作環境

- Ubuntu 24.04
- Python 3.12
- 外部ライブラリ不要

## インストール方法

```bash
git clone https://github.com/arazinn/rsa_cryptography.git
cd rsa_cryptography
mkdir -p ~/.local/bin
install -m 755 rsa ~/.local/bin/rsa
```

PATHを設定します。

```bash
export PATH="$HOME/.local/bin:$PATH"
```

PATHの設定を永続化する場合は、以下を実行してください。

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

インストール後は、任意のディレクトリから `rsa` コマンドを実行できます。

## 使用方法

### 1. 鍵の生成

```console
$ rsa keygen
```

公開鍵 `public.key` と秘密鍵 `private.key` が、
実行したディレクトリに生成されます。

### 2. 暗号化

```console
$ echo "Hello World" | rsa encrypt
```

標準入力から受け取った文字列を暗号化し、
JSON形式で標準出力へ出力します。

暗号文をファイルに保存する場合は、以下を実行します。

```console
$ echo "Hello World" | rsa encrypt > cipher.json
```

### 3. 復号

```console
$ rsa decrypt < cipher.json
Hello World
```

標準入力から受け取った暗号文を復号し、
元の文字列を標準出力へ出力します。

### 4. パイプを使用した暗号化と復号

```console
$ echo "Hello World" | rsa encrypt | rsa decrypt
Hello World
```

## コマンド一覧

| コマンド | 機能 |
| --- | --- |
| `rsa keygen` | 公開鍵と秘密鍵の生成 |
| `rsa encrypt` | 標準入力から受け取った文字列の暗号化 |
| `rsa decrypt` | 標準入力から受け取った暗号文の復号 |

## 注意事項

- ASCII文字のみ対応しています。
- 入力末尾の改行は暗号化対象に含まれません。
- 暗号化と復号には対応する鍵の組を使用してください。
- 鍵ファイルは実行したディレクトリに保存されます。
- 秘密鍵を第三者に公開しないでください。
- 本プログラムはRSA暗号の学習を目的としています。
- 実際の機密情報の暗号化には使用できません。

## テスト

Python標準ライブラリの `unittest` と
`subprocess` を使用しています。

リポジトリ内で以下のコマンドを実行します。

```bash
python3 -m unittest discover -v
```

以下の項目をテストします。

- 鍵生成
- 標準入力を使用した暗号化
- 標準入力を使用した復号
- 標準出力と標準エラー出力
- モード未指定時の異常終了
- 不正なモードへの対応
- 非ASCII文字への対応

GitHub Actionsでも自動テストを実行します。

### テスト環境

- Ubuntu 24.04
- Python 3.12

## アンインストール方法

```bash
rm ~/.local/bin/rsa
```

生成された鍵や暗号文は削除されません。

## ライセンス

本ソフトウェアはMIT Licenseのもとで公開されています。

詳細は [LICENSE](LICENSE) を参照してください。

## 著作権

Copyright (c) 2026 Akito Yamada