import {Request,Response,NextFunction} from 'express';
export function notFound(_req:Request,res:Response){res.status(404).json({error:'Route not found'});}
export function errorHandler(err:any,_req:Request,res:Response,_next:NextFunction){const status=err.status||400;res.status(status).json({error:status>=500?'Internal server error':err.message||'Request failed'});}
