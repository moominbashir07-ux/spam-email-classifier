import React from 'react';
import { PageContainer } from '../components/Layout/PageContainer';
import { CursorSpotlight } from '../components/Hero/CursorSpotlight';
import { HeroSection } from '../components/Hero/HeroSection';

export const Home = () => {
  return (
    <PageContainer withSpotlight>
      <CursorSpotlight>
        <HeroSection />
      </CursorSpotlight>
    </PageContainer>
  );
};
