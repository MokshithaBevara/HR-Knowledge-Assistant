import re


def split_text(text, chunk_size=800, overlap=150):

    lines = text.splitlines()

    chunks = []
    heading_stack = []
    current_content = []

    def save_chunk(content):

        content = content.strip()

        if not content:
            return

        heading_context = " > ".join(heading_stack)

        full_content = f"{heading_context}\n{content}"

        if len(full_content) <= chunk_size:
            chunks.append({
                "content": full_content,
                "section": heading_context
            })
            return

        paragraphs = [
            p.strip()
            for p in re.split(r"\n\s*\n", content)
            if p.strip()
        ]

        current_chunk = ""

        for paragraph in paragraphs:

            if len(paragraph) > chunk_size:
                if current_chunk:
                    chunks.append({
                        "content": f"{heading_context}\n{current_chunk}",
                        "section": heading_context
                    })
                    current_chunk = ""

                start = 0

                while start < len(paragraph):
                    part = paragraph[start:start + chunk_size]

                    chunks.append({
                        "content": f"{heading_context}\n{part}",
                        "section": heading_context
                    })

                    start += chunk_size - overlap

            elif len(current_chunk) + len(paragraph) + 2 <= chunk_size:
                current_chunk += (
                    "\n\n" + paragraph if current_chunk else paragraph
                )

            else:
                chunks.append({
                    "content": f"{heading_context}\n{current_chunk}",
                    "section": heading_context
                })
                current_chunk = paragraph

        if current_chunk:
            chunks.append({
                "content": f"{heading_context}\n{current_chunk}",
                "section": heading_context
            })

    for line in lines:

        match = re.match(r"^(#{1,6})\s+(.+)", line)

        if match:
            save_chunk("\n".join(current_content))
            current_content = []

            level = len(match.group(1))
            heading = match.group(2).strip()

            heading_stack = heading_stack[:level - 1]
            heading_stack.append(heading)

        else:
            current_content.append(line)

    save_chunk("\n".join(current_content))

    return chunks