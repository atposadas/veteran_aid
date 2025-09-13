.DEFAULT_GOAL := all
SHELL := bash
FRONTEND_PATH := client

exec:
	cd $(FRONTEND_PATH)
	npm install -g n
	n lts && n prune
	npm install
	npm run
