# 論文を手元でビルドする(macOS / Linux)。Windows では VS Code の自動ビルドか Overleaf を使う
#   make        build/main.pdf を作る
#   make watch  保存するたびにビルドし直す(Ctrl-C で止める)
#   make clean  build/ を消す

export PATH := /Library/TeX/texbin:$(PATH)

BUILD := $(CURDIR)/build
LATEXMK := cd tex && latexmk -outdir="$(BUILD)" -interaction=nonstopmode -file-line-error -halt-on-error

.PHONY: all watch clean

all:
	@mkdir -p "$(BUILD)"
	@$(LATEXMK) main.tex > "$(BUILD)/make.txt" 2>&1 || { tail -n 30 "$(BUILD)/make.txt"; echo "ビルドに失敗しました。詳細は build/make.txt と build/main.log"; exit 1; }
	@grep -E 'LaTeX Warning: (Reference|Citation|There were undefined)|multiply defined' "$(BUILD)/main.log" || true
	@echo "build/main.pdf を作りました"

watch:
	$(LATEXMK) -pvc -view=none main.tex

clean:
	rm -rf "$(BUILD)"
