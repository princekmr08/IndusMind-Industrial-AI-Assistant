import {
  FaPlus,
  FaUpload,
  FaSearch,
  FaFolderOpen,
  FaHistory,
  FaFileAlt,
} from "react-icons/fa";

import { NavLink, useNavigate } from "react-router-dom";

import { createSession } from "../../services/chatService";


function Sidebar({ documents = [] }) {

  const navigate = useNavigate();


  const menu = [
    {
      title: "New Chat",
      icon: <FaPlus />,
      path: "/chat",
    },
    {
      title: "Upload",
      icon: <FaUpload />,
      path: "/chat",
    },
    {
      title: "Documents",
      icon: <FaFolderOpen />,
      path: "/documents",
    },
    {
      title: "Semantic Search",
      icon: <FaSearch />,
      path: "/search",
    },
  ];



  async function handleNewChat() {

    try {

      const session = await createSession(
        "New Industrial Chat"
      );


      localStorage.setItem(
        "sessionId",
        session.session_id
      );


      window.location.reload();


    } catch(error) {

      console.error(
        "Failed creating session:",
        error
      );

    }

  }



  return (

    <aside className="w-72 bg-slate-900 border-r border-white/10 flex flex-col">


      <div className="p-5">

        <button

          onClick={handleNewChat}

          className="
            w-full
            py-3
            rounded-xl
            bg-cyan-500
            hover:bg-cyan-400
            transition
            text-white
            font-semibold
            shadow-lg
            shadow-cyan-500/20
          "

        >

          + New Chat

        </button>

      </div>



      <div className="px-3 space-y-2">


        {menu.map((item) => (

          <NavLink

            key={item.title}

            to={item.path}

            className={({ isActive }) =>

              `w-full flex items-center gap-4 rounded-xl px-4 py-3 transition ${
                isActive
                ? "bg-cyan-500 text-white"
                : "text-slate-300 hover:bg-slate-800 hover:text-cyan-400"
              }`

            }

          >

            {item.icon}

            {item.title}

          </NavLink>

        ))}


      </div>




      <div className="mt-8 px-5">


        <div className="flex items-center gap-3 text-slate-400 text-sm mb-3">

          <FaHistory />

          Uploaded Documents

        </div>



        <div className="space-y-2 max-h-64 overflow-y-auto">


          {
            documents.length === 0

            ?

            (

              <div className="text-slate-500 text-sm">

                No documents uploaded

              </div>

            )

            :

            (

              documents.map((doc) => (

                <div

                  key={doc._id}

                  className="
                    bg-slate-800
                    rounded-lg
                    p-3
                    text-sm
                    text-slate-300
                    hover:bg-slate-700
                    transition
                    cursor-pointer
                    flex
                    items-center
                    gap-3
                  "

                >

                  <FaFileAlt className="text-cyan-400" />


                  <span className="truncate">

                    {doc.filename}

                  </span>


                </div>

              ))

            )

          }


        </div>


      </div>




      <div className="mt-auto p-5">


        <div className="rounded-xl bg-gradient-to-br from-cyan-500 to-blue-600 p-4">


          <h3 className="font-bold">

            AI Ready 🚀

          </h3>


          <p className="text-sm mt-2">

            Upload documents and start chatting with your industrial knowledge base.

          </p>


        </div>


      </div>


    </aside>

  );

}


export default Sidebar;