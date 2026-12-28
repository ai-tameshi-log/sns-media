// 第23話 年越しジャンプ：場面の長さ（秒）
export const L=[5.6,4.6,5.4,5.8,5.8,5.4,6.2,7.4,6.0,4.8,5.6];
export const CUT=[0];for(const l of L)CUT.push(+(CUT.at(-1)+l).toFixed(3));
export const END=CUT.at(-1);
