import React from 'react';
import {Composition} from 'remotion';
import {Temporada, TEMP_TOTAL} from './Temporada';
import {RecordeReel, REEL_TOTAL, RecordeStory, STORY_TOTAL} from './Recorde';

export const Root: React.FC = () => (
  <>
    <Composition id="RecordeReel" component={RecordeReel} durationInFrames={REEL_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="RecordeStory" component={RecordeStory} durationInFrames={STORY_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="Temporada" component={Temporada} durationInFrames={TEMP_TOTAL} fps={30} width={1080} height={1920} />
  </>
);
