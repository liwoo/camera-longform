import React from 'react';
import {Composition} from 'remotion';
import {LF3, FPS, TOTAL} from './LF3';
import {Hook, HOOK_TOTAL} from './Hook';
export const Root: React.FC = () => (
  <>
    <Composition id="LF3" component={LF3} width={1920} height={1080} fps={FPS} durationInFrames={Math.round(TOTAL * FPS)} />
    <Composition id="Hook" component={Hook} width={1920} height={1080} fps={FPS} durationInFrames={Math.round(HOOK_TOTAL * FPS)} />
  </>
);
