import { useEffect, useState } from "react";

import {
  getDocuments,
  deleteDocument,
} from "../services/documentService";


function Documents() {


  const [documents, setDocuments] = useState([]);

  const [loading, setLoading] = useState(true);



  useEffect(() => {

    loadDocuments();

  }, []);



  async function loadDocuments() {

    try {

      setLoading(true);


      const docs = await getDocuments();


      setDocuments(docs);


    } catch (error) {

      console.error(
        "Failed loading documents:",
        error
      );

    }


    setLoading(false);

  }



  async function handleDelete(id) {

    const confirmDelete = window.confirm(
      "Delete this document?"
    );


    if (!confirmDelete) return;



    try {

      await deleteDocument(id);


      setDocuments((prev) =>
        prev.filter(
          (doc) => doc._id !== id
        )
      );


    } catch (error) {

      console.error(
        "Delete failed:",
        error
      );

    }

  }



  return (

    <div className="flex-1 bg-slate-950 text-white p-8">


      <h1 className="text-4xl font-bold">
        📂 Documents
      </h1>


      <p className="text-slate-400 mt-3">
        Manage all uploaded industrial documents.
      </p>



      <div className="mt-8">


        {
          loading

          ?

          (

            <p className="text-slate-400">
              Loading documents...
            </p>

          )

          :

          documents.length === 0

          ?

          (

            <p className="text-slate-500">
              No documents uploaded yet.
            </p>

          )

          :

          (

            <div className="grid gap-4">


              {
                documents.map((doc) => (

                  <div

                    key={doc._id}

                    className="
                      bg-slate-900
                      border
                      border-white/10
                      rounded-xl
                      p-5
                      flex
                      items-center
                      justify-between
                    "

                  >


                    <div>


                      <h2 className="font-semibold text-lg">

                        📄 {doc.filename}

                      </h2>



                      <p className="text-sm text-slate-400 mt-2">

                        Status:
                        {" "}
                        <span className="text-cyan-400">

                          {doc.status}

                        </span>

                      </p>



                      <p className="text-sm text-slate-500">

                        Uploaded:
                        {" "}

                        {
                          new Date(
                            doc.uploaded_at
                          ).toLocaleString()
                        }

                      </p>


                    </div>



                    <button

                      onClick={() =>
                        handleDelete(doc._id)
                      }

                      className="
                        bg-red-500
                        hover:bg-red-600
                        px-4
                        py-2
                        rounded-lg
                        font-semibold
                      "

                    >

                      Delete

                    </button>



                  </div>

                ))

              }


            </div>

          )

        }


      </div>


    </div>

  );

}


export default Documents;