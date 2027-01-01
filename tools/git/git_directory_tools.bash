# Source this file in Bash. It adds three commands and repository-name completion.
# Adapted from the lab's git_branches.sh, git_update.sh and git_directory_tools.bash.
# gstat                     show local status for all clones in ~/git
# gfetch robotics_tutorials   refresh origin references without changing files
# gpull robotics_tutorials    fast-forward a clean main branch if possible
# Use --all instead of a name to update every trusted, non-symlinked clone.

if [[ ${BASH_SOURCE[0]} == "$0" ]]; then
    echo 'To add these commands to your terminal, run source ~/git/robotics_tutorials/tools/git/git_directory_tools.bash' >&2
    exit 2
fi

# Print direct clone names separated by NULs so spaces in names survive.
_mrs_git_names() (
    unset GLOBIGNORE
    shopt -s nullglob dotglob
    shopt -u failglob
    set +f
    local dir
    for dir in "$HOME"/git/*; do
        if [[ -e "$dir/.git" ]]; then
            printf '%s\0' "${dir##*/}"
        fi
    done
)

_mrs_git_complete() {
    local prefix=${COMP_WORDS[COMP_CWORD]} name quoted
    COMPREPLY=()
    if [[ ${COMP_WORDS[1]} == --all ]]; then return 0; fi
    if [[ $COMP_CWORD == 1 && $prefix == -* && --all == "$prefix"* ]]; then
        COMPREPLY+=(--all)
    fi
    while IFS= read -r -d '' name; do
        printf -v quoted '%q' "$name"
        if [[ $quoted == "$prefix"* || $name == "$prefix"* ]]; then
            COMPREPLY+=("$quoted")
        fi
    done < <(_mrs_git_names)
}

# repo, branch, state, upstream and counts are local to the current clone below.
_mrs_git_run() {
    # Suppress remote URLs in errors printed to a shared screen.
    if ! command timeout 90 git -C "$repo" "$@" </dev/null 2>/dev/null; then
        printf '%s: %s failed. Inspect this clone individually.\n' "${repo##*/}" "$1" >&2
        return 1
    fi
}

_mrs_git_status() {
    local report line
    report=$(_mrs_git_run status --porcelain=v2 --branch --ahead-behind \
        --untracked-files=normal --ignore-submodules=none) || return 1
    branch=unknown
    state=clean
    upstream='no upstream'
    counts=''
    while IFS= read -r line; do
        case $line in
            '# branch.head '*) branch=${line#\# branch.head } ;;
            '# branch.upstream '*) upstream=${line#\# branch.upstream } ;;
            '# branch.ab '*) counts=" ${line#\# branch.ab }" ;;
            '# '*) ;;  # Other Git headers
            *) state=dirty ;;
        esac
    done <<< "$report"
}

_mrs_git_skip_reason() {
    local gitdir marker
    if [[ $branch != main ]]; then
        printf 'on %s, expected main' "$branch"
    elif [[ $state != clean ]]; then
        printf 'staged, modified or untracked files'
    elif [[ $upstream != origin/main ]]; then
        printf 'tracking %s, expected origin/main' "$upstream"
    else
        gitdir=$(_mrs_git_run rev-parse --absolute-git-dir) || return 1
        for marker in MERGE_HEAD REVERT_HEAD CHERRY_PICK_HEAD BISECT_START \
                      rebase-merge rebase-apply sequencer index.lock; do
            if [[ -e "$gitdir/$marker" ]]; then
                printf 'Git operation in progress (%s)' "$marker"
                break
            fi
        done
    fi
}

_mrs_git_one() {
    local action=$1 name=$2 repo="$HOME/git/$2"
    local branch state upstream counts reason target ahead behind
    local -a fetch=(fetch --no-tags --no-prune --no-recurse-submodules origin)
    if [[ ! -e "$repo/.git" ]]; then
        printf '%s: missing Git checkout\n' "$name" >&2
        return 1
    fi
    if [[ $action == gfetch ]]; then
        _mrs_git_run "${fetch[@]}" >/dev/null || return 1
    fi
    _mrs_git_status || return 1
    if [[ $action != gpull ]]; then
        printf '%s: %s  %s  %s%s\n' "$name" "$branch" "$state" "$upstream" "$counts"
        return 0
    fi

    # Check both before and after the network request. Never switch branches.
    reason=$(_mrs_git_skip_reason) || return 1
    if [[ -z $reason ]]; then
        _mrs_git_run "${fetch[@]}" refs/heads/main:refs/remotes/origin/main >/dev/null || return 1
        _mrs_git_status || return 1
        reason=$(_mrs_git_skip_reason) || return 1
    fi
    if [[ -n $reason ]]; then
        printf '%s: skip: %s\n' "$name" "$reason"
        return 0
    fi

    # Use the exact commit we checked. Preserve ignored files and never autostash.
    target=$(_mrs_git_run rev-parse --verify refs/remotes/origin/main) || return 1
    counts=$(_mrs_git_run rev-list --left-right --count "HEAD...$target") || return 1
    IFS=$'\t ' read -r ahead behind <<< "$counts"
    if (( ahead && behind )); then
        printf '%s: skip: diverged\n' "$name"
    elif (( ahead )); then
        printf '%s: skip: local commits ahead\n' "$name"
    elif (( !behind )); then
        printf '%s: up to date\n' "$name"
    else
        _mrs_git_run merge --ff-only --no-autostash --no-overwrite-ignore "$target" >/dev/null || return 1
        printf '%s: advanced %s commit(s) to %.10s\n' "$name" "$behind" "$target"
    fi
}

# A subshell keeps all environment changes out of the student's terminal.
_mrs_git_folders() (
    local action=$1 name failed=0
    shift
    shopt -u nocasematch  # Git distinguishes main from Main.
    unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE
    export GIT_TERMINAL_PROMPT=0
    if [[ ! -d "$HOME/git" ]]; then
        printf 'Missing folder: %s/git\n' "$HOME" >&2
        return 2
    fi
    if [[ $# == 0 && $action != gstat ]] || [[ ${1:-} == --help ]]; then
        printf 'Usage: %s REPOSITORY [MORE...] or %s --all\n' "$action" "$action" >&2
        if [[ ${1:-} == --help ]]; then return 0; fi
        return 2
    fi
    if [[ $# == 0 || ( $# == 1 && $1 == --all ) ]]; then
        while IFS= read -r -d '' name; do
            if [[ $action != gstat && -L "$HOME/git/$name" ]]; then
                printf '%s: skip: name a symlink explicitly\n' "$name"
                continue
            fi
            _mrs_git_one "$action" "$name" || failed=1
        done < <(_mrs_git_names)
    else
        for name in "$@"; do
            if [[ -z $name || $name == . || $name == .. || $name == */* || $name == --all ]]; then
                echo 'Use direct folder names in ~/git or --all by itself.' >&2
                return 2
            fi
        done
        for name in "$@"; do
            _mrs_git_one "$action" "$name" || failed=1
        done
    fi
    return "$failed"
)

# Respect the user's existing commands, aliases and completion definitions.
_mrs_git_register() {
    local name
    for name in gstat gfetch gpull; do
        if type -t "$name" >/dev/null || alias "$name" &>/dev/null; then
            continue
        fi
        case $name in
            gstat)  function gstat  { _mrs_git_folders gstat "$@"; } ;;
            gfetch) function gfetch { _mrs_git_folders gfetch "$@"; } ;;
            gpull)  function gpull  { _mrs_git_folders gpull "$@"; } ;;
        esac
        if ! complete -p "$name" &>/dev/null; then
            complete -F _mrs_git_complete "$name"
        fi
    done
}
_mrs_git_register
