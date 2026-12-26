# Quiet white in other slide tools

The same colors and fonts, set once at the top. These cover color and type. Follow SKILL.md for the layouts.

## Beamer

```latex
\documentclass[aspectratio=169,11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage{helvet}
\definecolor{page}{HTML}{FFFFFF}
\definecolor{ink}{HTML}{22262B}
\definecolor{quiet}{HTML}{646C76}
\definecolor{panel}{HTML}{F7F8F9}
\definecolor{accent}{HTML}{3E6C94}
\definecolor{strong}{HTML}{3E6C94}
\definecolor{titlecolor}{HTML}{22262B}
\definecolor{onaccent}{HTML}{FFFFFF}
\setbeamercolor{background canvas}{bg=page}
\setbeamercolor{normal text}{fg=ink}
\setbeamercolor{frametitle}{fg=titlecolor}
\setbeamercolor{title}{fg=ink}
\setbeamercolor{structure}{fg=strong}
\setbeamercolor{alerted text}{fg=strong}
\setbeamercolor{block title}{fg=onaccent,bg=accent}
\setbeamercolor{block body}{fg=ink,bg=panel}
\setbeamerfont{frametitle}{size=\Large,series=\mdseries}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{footline}{\hfill\color{quiet}\small\insertframenumber\hspace{1em}\vspace{.7em}}
\setbeamersize{text margin left=1.04cm,text margin right=1.04cm}
\title{Your title}
\author{Speaker}
\institute{Affiliation}
\date{Event, date}
\begin{document}
\begin{frame}[plain]\titlepage\end{frame}
\begin{frame}{The title states the message in one sentence}
  \begin{columns}
    \column{.62\textwidth} % \includegraphics[width=\linewidth]{figure}
    \column{.34\textwidth}\begin{block}{What to see}One short sentence.\end{block}
  \end{columns}
  \note{What you say.}
\end{frame}
\end{document}
```

## Quarto revealjs

Save as `style.scss` and set `format: revealjs: theme: [default, style.scss]`.

```scss
/*-- scss:defaults --*/
$body-bg: #FFFFFF;
$body-color: #22262B;
$link-color: #3E6C94;
$font-family-sans-serif: 'Calibri', sans-serif;
$presentation-heading-font: 'Calibri', sans-serif;
$presentation-heading-color: #22262B;
$presentation-heading-font-weight: normal;
$presentation-font-size-root: 32px;
$presentation-h2-font-size: 1.5em;
/*-- scss:rules --*/
.reveal .slides { text-align: left; }
.reveal h2 { text-transform: none; }
.reveal strong { color: #3E6C94; }
.reveal .panel { background: #F7F8F9; padding: .6em .8em; }
.reveal .source { color: #646C76; font-size: .6em; }
```

## Marp

Put this at the top of the Markdown file.

```markdown
---
marp: true
size: 16:9
paginate: true
style: |
  section { background: #FFFFFF; color: #22262B; font-family: 'Calibri', sans-serif; font-size: 28px; padding: 60px 106px; }
  h1, h2 { font-family: 'Calibri', sans-serif; font-weight: normal; text-transform: none; color: #22262B; }
  h2 { font-size: 45px; }
  strong { color: #3E6C94; }
  section::after { color: #646C76; }
  blockquote { background: #F7F8F9; border: 0; padding: .6em .8em; color: #22262B; }
---
```

## Google Slides and Keynote

Open or import the .pptx from this skill. In Google Slides check Cambria and Calibri after import, because it may swap fonts.
