export const L=[2.0,2.3,2.7,2.6,2.1,2.6,2.9,2.3,3.0,2.5,2.2,2.9,1.9,3.6,2.5,1.9,2.2,2.5,4.5,1.9,2.4,3.8,2.5,2.8,3.3];
export const CUT=[0];for(const l of L)CUT.push(+(CUT.at(-1)+l).toFixed(3));
export const END=CUT.at(-1);
