class MetadataBuilder:

    @staticmethod
    def build(

        chunk_no,

        document

    ):

        return {

            "chunk_no": chunk_no,

            # "document_id": str(document["_id"]),
            "document_id": document["_id"],

            "filename": document["filename"],

            "extension": document["extension"]

        }