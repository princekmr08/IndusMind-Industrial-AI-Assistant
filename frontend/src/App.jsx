import { Routes, Route, Navigate } from "react-router-dom";

import Dashboard from "./pages/Dashboard";
import Documents from "./pages/Documents";
import Search from "./pages/Search";
import Settings from "./pages/Settings";


function App() {

  return (

    <Routes>


      {/* Default */}

      <Route
        path="/"
        element={
          <Navigate
            to="/chat"
            replace
          />
        }
      />



      {/* Chat */}

      <Route

        path="/chat"

        element={
          <Dashboard />
        }

      />



      {/* Documents */}

      <Route

        path="/documents"

        element={
          <Documents />
        }

      />



      {/* Semantic Search */}

      <Route

        path="/search"

        element={
          <Search />
        }

      />



      {/* Settings */}

      <Route

        path="/settings"

        element={
          <Settings />
        }

      />



      {/* Unknown routes */}

      <Route

        path="*"

        element={
          <Navigate
            to="/chat"
            replace
          />
        }

      />


    </Routes>

  );

}


export default App;