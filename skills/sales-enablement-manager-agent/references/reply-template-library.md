# Reply template library

Save as `reply-templates.csv`.

```csv
question,chat_reply,email_reply,next_step,owner
How long does it take?,"Hello, thank you for asking. It usually takes <confirmed time>. Shall I start it for you?","Hello,\n\nThank you for your question. ...",offer to start,sales lead
Is there a fee?,"Hello. ...","Hello,\n\n...",share the fee page,sales lead
```

## Rules

- Greeting is fixed: "Hello" or the local polite form. No first names, no "Sir" with a name.
- Chat replies stay under about three short lines. Email replies may carry detail.
- One next step per reply.
- Placeholders like `<confirmed time>` must be filled from confirmed facts before the library ships.
- Review the library every month with two reps.
