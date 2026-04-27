from django.core.management.base import BaseCommand
import json
import os
from django.conf import settings
from rag_app.models import Document
from rag_app.services.embedding_service import get_embedding
from django.db import transaction

class Command(BaseCommand):
    help = "Load documents and generate embeddings"

    def handle(self, *args, **kwargs):
        file_path = os.path.join(settings.BASE_DIR, "data", "docs.json")

        #  Check file exists
        if not os.path.exists(file_path):
            self.stdout.write(self.style.ERROR(f"File not found: {file_path}"))
            return

        #  Load JSON safely
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                docs = json.load(f)
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Invalid JSON file: {str(e)}"))
            return

        if not isinstance(docs, list):
            self.stdout.write(self.style.ERROR("docs.json must be a list of objects"))
            return

        loaded_count = 0
        skipped_count = 0
        error_count = 0

        for doc in docs:
            content = doc.get("content")

            if not content:
                skipped_count += 1
                continue

            #  Avoid duplicates
            if Document.objects.filter(content=content).exists():
                self.stdout.write(f"Skipping duplicate: {content[:30]}...")
                skipped_count += 1
                continue

            try:
                #  Generate embedding
                emb = get_embedding(content)
                if not emb:
                    raise ValueError("Empty embedding returned")
                #  Atomic DB write
                with transaction.atomic():
                    Document.objects.create(
                        content=content,
                        embedding=emb
                    )
                loaded_count += 1
                self.stdout.write(self.style.SUCCESS(f"Loaded: {content[:40]}..."))
            except Exception as e:
                error_count += 1
                self.stdout.write(self.style.ERROR(f"Error processing doc: {str(e)}"))
        #  Final summary
        self.stdout.write(self.style.SUCCESS("\n===== SUMMARY ====="))
        self.stdout.write(f"Loaded: {loaded_count}")
        self.stdout.write(f"Skipped: {skipped_count}")
        self.stdout.write(f"Errors: {error_count}")
        self.stdout.write(self.style.SUCCESS("Data Loaded Successfully!"))