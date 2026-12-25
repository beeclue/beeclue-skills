# Optional Instagram adapter

Use only for an explicitly authorized post to the verified professional account. See [Meta’s Instagram API with Facebook Login](https://www.postman.com/meta/instagram/documentation/6yqw8pt/instagram-api). This is separate from builds. Never upload files to hosting automatically. Require the approved final video already accessible to Meta at an approved HTTPS URL. Check rights, caption, disclosure and release gates first.

Set IG_USER_ID, IG_GRAPH_VERSION, IG_PAGE_ACCESS_TOKEN and IG_VIDEO_URL in a trusted environment. Do not log them. Use a plain caption-only text file and one durable new state file per approved post. Run python3 -B scripts/instagram.py ACTION ACCOUNT_ID CAPTION_FILE STATE_FILE.

- plan is offline. Verify account and asset independently.
- create --approve-upload-once sends the caption and URL to Meta. Wait for status to report FINISHED.
- publish --approve-publish-once requires explicit permission and rechecks status. Check the returned media on Instagram. Keep state and lock. On uncertainty inspect the account before any retry.

The adapter supports a basic Reel and caption. Use the browser for local-file upload, custom covers, AI labels, location or other required settings. Never drop those settings for efficiency.
