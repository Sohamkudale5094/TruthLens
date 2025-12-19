from src.models.document_embeddings import Embedding
from src.models.document_summary import DocumentSummary
from sqlalchemy.orm import Session
from src.models.session import db



from sqlalchemy import desc

def search_summary_table(question_embedding):
    results = (
        db.query(
            DocumentSummary.id
            # (1 - DocumentSummary.embeddings_stored.cosine_distance(question_embedding)).label("score")
        )
        .order_by(
            # desc(DocumentSummary.uploaded_at),
            desc((1 - DocumentSummary.embeddings_stored.cosine_distance(question_embedding)))
        )
        .filter(
            (1 - DocumentSummary.embeddings_stored.cosine_distance(question_embedding)) > 0.40,
        )
        .limit(3)
        .all()
    )
    print(results)
    return results
    

def search_embeddings_table(question_embedding,document_ids):
    results = (
        db.query(

            Embedding.document_name,
            Embedding.chunks,
            # (1 - Embedding.text_embeddings.cosine_distance(question_embedding)).label("score")

        )
        .order_by(
            # desc(Embedding.uploaded_at),
            desc((1 - Embedding.text_embeddings.cosine_distance(question_embedding)))
        )
        .filter(
            Embedding.document_id.in_(document_ids),
            (1 - Embedding.text_embeddings.cosine_distance(question_embedding)) > 0.50
        )
        .limit(8)
        .all()
    )

    return results

