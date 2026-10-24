import {AnalysisError} from "./AnalysisError";

export function AIAnalysisPanel({message}: {message: string | null}) {

  return(
        <section>  
            <h2>AI Analysis</h2>

            {/* SCRUM 39: add the Analysis controls and results here*/}
            
            <AnalysisError message = {message} />;
        </section>
  )
}