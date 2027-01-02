export const L=[2.5,2.7,2.7,2.1,1.7,1.6,1.9,2.3,3.3,2.1,3.2,2.5,2.3,2.4,2.5,2.2,2.6,3.4,2.0,2.6,3.9,2.1,2.8,2.4,2.2,3.2];
export const CUT=[0];for(const l of L)CUT.push(+(CUT.at(-1)+l).toFixed(3));
export const END=CUT.at(-1);
