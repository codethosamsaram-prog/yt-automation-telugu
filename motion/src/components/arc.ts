import React from "react";

/** Act-level pace (Cutting 2016, 180 films: motion high at the hook, calmer through the setup, rising again at the
 * climax): a smooth per-scene camera-energy multiplier set by ytauto/motion_engine.py `_arc`. 1 = the base move. */
export const ArcCtx = React.createContext(1);
