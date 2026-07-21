import { FaRobot, FaBell } from "react-icons/fa";
import { HiOutlineSparkles } from "react-icons/hi";


function Navbar() {

  return (

    <header
      className="
        h-16
        bg-slate-900/80
        backdrop-blur-md
        border-b
        border-slate-800
        flex
        items-center
        justify-between
        px-8
      "
    >


      <div className="flex items-center gap-3">


        <div
          className="
            h-11
            w-11
            rounded-xl
            bg-cyan-500
            flex
            items-center
            justify-center
            shadow-lg
            shadow-cyan-500/30
          "
        >

          <FaRobot className="text-white text-xl"/>

        </div>



        <div>

          <h1 className="text-white font-bold text-xl">
            🤖 IndusMind
          </h1>


          <p className="text-slate-400 text-xs">
            Industrial AI Assistant
          </p>


        </div>


      </div>




      <div className="flex items-center gap-5">


        <button
          className="
            text-slate-400
            hover:text-cyan-400
            transition
          "
        >

          <HiOutlineSparkles className="text-2xl"/>

        </button>



        <button
          className="
            text-slate-400
            hover:text-cyan-400
            transition
          "
        >

          <FaBell/>

        </button>



        <div
          className="
            h-10
            w-10
            rounded-full
            bg-cyan-500
            flex
            items-center
            justify-center
            border-2
            border-cyan-400
          "
        >

          <FaRobot className="text-white"/>

        </div>


      </div>


    </header>

  );

}


export default Navbar;