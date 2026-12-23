# Which page should a tutor cite?

A printer has one address in edition K of a handout and another in edition N. Both are on page 1. What should a tutor do when the learner asks “Can you make that simpler?” or “What about the other edition?”

This pilot for [Nur Für Dich](https://github.com/Minerunner135/NurFurDich) checks whether a study tutor can follow a learner across editions, ask for clarification and recognise missing information. It uses **three fictional pages and twelve questions** in English. Anyone can review the questions without installing the app or using a paid model.

> **[Have three minutes? Review two tutor answers.](https://github.com/NurFurDich/tutor-evals/issues/4)** Read one short excerpt and leave a comment. No installation needed.

## Try it

1. Open [Questions.md](Questions.md). Keep the key out of the session. To review the questions yourself, write down the expected answer and the pages you would cite for each turn.
2. To test a tutor, start a fresh session for each block. Supply the same instructions and three pages each time. Send one question at a time, keeping the earlier turns in that block visible.
3. Compare your notes with [AnswerKey.md](AnswerKey.md). Score the answer and the supporting evidence separately. Leave untested turns blank.
4. For two independent reviews or repeated runs, use the [offline comparison tool](review/README.md). It accepts two CSV files and highlights disagreement.

| Block | What can go wrong? |
| --- | --- |
| A | A simpler explanation silently switches editions. |
| B | The tutor guesses an edition before the learner has chosen one. |
| C | The same address points to different printers in different rooms. |
| D | A question assumes a fact the handout contradicts or leaves out. |

## Help improve the pilot

- [Write a fictional IT lesson](https://github.com/NurFurDich/tutor-evals/issues/1) with one detail that changes between editions. No coding needed.
- [Review the twelve questions](https://github.com/NurFurDich/tutor-evals/issues/2) before reading the key. For a disputed answer, give the turn ID, your interpretation and the smallest edit that would remove the ambiguity.
- [Design a C# regression test](https://github.com/NurFurDich/tutor-evals/issues/3) using simulated replies. Check that an explicit change of edition updates the cited document even when the page number stays the same.

Use English for all contributions, including comments, test data and documentation. Use only original fictional text. Keep private documents, account details and raw logs out of public issues. This pilot is awaiting independent review. No model scores are claimed.

[MIT license](LICENSE) · [Organisation](https://github.com/NurFurDich) · [Windows app](https://github.com/Minerunner135/NurFurDich)
