import { Request, Response, NextFunction } from 'express';
import jwt from 'jsonwebtoken';
export type AuthUser={id:string;role:string};
declare global { namespace Express { interface Request { user?: AuthUser } } }
export function auth(req:Request,res:Response,next:NextFunction){const token=req.headers.authorization?.replace(/^Bearer\s+/i,'');if(!token){return res.status(401).json({error:'Authentication required'});}try{req.user=jwt.verify(token,process.env.JWT_SECRET||'dev-secret-change-me') as AuthUser;next();}catch{return res.status(401).json({error:'Invalid or expired token'});}}
export function roles(...allowed:string[]){return (req:Request,res:Response,next:NextFunction)=>{if(!req.user||!allowed.includes(req.user.role)){return res.status(403).json({error:'Insufficient permissions'});}next();};}
