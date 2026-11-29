#!/usr/bin/env bash

alias ll='ls -alGh'
alias brewski='brew update && brew upgrade && brew cleanup; brew doctor'
alias gpa="echo pull all repositories; git-pull-all"
alias mvn="mvn -Duser.timezone=UTC"

function catw() {
   cat `which $1`
}

function docker-kill-all() {
    docker container kill $(docker ps -q)
}


# personal aliases:
alias ffmpeg='ffmpeg -hide_banner'
alias ffprobe='ffprobe -hide_banner'
alias private-terminal='export LOGHISTORY=false'
