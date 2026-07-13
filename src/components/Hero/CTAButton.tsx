import React from 'react';
import { AnimatedButton } from '../Common/AnimatedButton';

interface CTAButtonProps extends React.ComponentProps<typeof AnimatedButton> {
  icon?: React.ReactNode;
}

export const CTAButton: React.FC<CTAButtonProps> = ({ children, icon, ...props }) => {
  return (
    <AnimatedButton {...props}>
      {children}
      {icon && <span className="ml-2">{icon}</span>}
    </AnimatedButton>
  );
};
