import { useState } from "react";

import { semanticSearch } from "../services/searchService";


function Search() {

  const [query, setQuery] = useState("");

  const [results, setResults] = useState([]);

  const [loading, setLoading] = useState(false);



  async function handleSearch(e) {

    e.preventDefault();


    if (!query.trim()) return;


    setLoading(true);


    try {

      const data = await semanticSearch(
        query,
        5
      );


      setResults(data);


    } catch (error) {

      console.error(
        "Search failed:",
        error
      );

    }


    setLoading(false);

  }



  return (

    <div className="flex-1 bg-slate-950 text-white p-8">


      <h1 className="text-4xl font-bold">
        🔍 Semantic Search
      </h1>


      <p className="text-slate-400 mt-3">
        Search across uploaded documents.
      </p>



      <form
        onSubmit={handleSearch}
        className="mt-8 flex gap-4"
      >

        <input

          value={query}

          onChange={(e) =>
            setQuery(e.target.value)
          }

          placeholder="Search documents..."

          className="
            flex-1
            bg-slate-800
            border
            border-slate-700
            rounded-xl
            px-5
            py-3
            outline-none
            text-white
          "

        />


        <button

          type="submit"

          className="
            bg-cyan-500
            hover:bg-cyan-600
            px-6
            rounded-xl
            font-semibold
          "

        >

          {
            loading
            ? "Searching..."
            : "Search"
          }

        </button>


      </form>




      <div className="mt-8 space-y-4">


        {results.map((item, index) => (

          <div

            key={index}

            className="
              bg-slate-800/70
              border
              border-white/10
              rounded-xl
              p-5
            "

          >

            <p className="text-cyan-300 font-semibold">

              {
                item.metadata?.filename ||
                "Document"
              }

            </p>


            <p className="mt-3 text-slate-200">

              {item.content}

            </p>


            {
              item.distance !== undefined && (

                <p className="mt-3 text-sm text-slate-400">

                  Distance: {item.distance}

                </p>

              )
            }


          </div>

        ))}


      </div>


    </div>

  );

}


export default Search;