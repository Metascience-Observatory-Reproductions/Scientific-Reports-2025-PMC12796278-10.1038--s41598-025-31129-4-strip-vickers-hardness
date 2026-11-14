% Regenerate the 1,200 Vickers hardness values (column 'value') in the six supplementary workbooks of
% Sun et al. (2025), Sci. Rep. 16:1392, and compare every cell with the published value.
% Runs in MATLAB and in GNU Octave.
%
% In MATLAB the recipe is one fresh session's worth of rng('default'):
%
%   rng('default');
%   Z = randn(200, 6);
%   strip2_operating = round(10*(181.5 + 17.9*Z(:,1)))/10;   % MOESM1, sheet A4
%   strip2_central   = round(10*(176.8 + 17.4*Z(:,2)))/10;   % MOESM5, sheet A5
%   strip2_drive     = round(10*(180.4 + 18.5*Z(:,3)))/10;   % MOESM6, sheet A6
%   strip1_operating = round(10*(170.3 + 17.7*Z(:,4)))/10;   % MOESM4, sheet A1
%   strip1_central   = round(10*(168.6 + 17.2*Z(:,5)))/10;   % MOESM2, sheet A2
%   strip1_drive     = round(10*(170.5 + 18.1*Z(:,6)))/10;   % MOESM3, sheet A3
%
% Octave's randn uses a different transform from MATLAB's, so under Octave the randn values are read
% from matlab_randn_seed0.csv (exported from MATLAB R2026b Update 1); the Mersenne Twister state is
% loaded from mt19937_seed5489_state.txt only to show that Octave's rand equals MATLAB's default rand.
% Under MATLAB, randn is computed and checked against matlab_randn_seed0.csv.

e = dlmread('matlab_randn_seed0.csv', ',', 1, 0);
if exist('OCTAVE_VERSION', 'builtin')
  z = e(:, 2);
  rand('state', load('mt19937_seed5489_state.txt'));
  src = 'Octave: randn read from matlab_randn_seed0.csv';
else
  rng('default');
  z = randn(1200, 1);
  fprintf('MATLAB randn equals matlab_randn_seed0.csv: %d\n', isequal(z, e(:, 2)));
  src = 'MATLAB: rng(''default''); randn';
end

sheets = {'A4-Strip 2# operating side', 'A5-Strip 2# central', 'A6-Strip 2# drive side', ...
          'A1-Strip 1# operating side', 'A2-Strip 1# central', 'A3-Strip 1# drive side'};
a = [181.5 176.8 180.4 170.3 168.6 170.5];
b = [17.9 17.4 18.5 17.7 17.2 18.1];

sheet = {}; nm = []; val = [];            % columns: file, sheet, cell, Name, value
fid = fopen('strip_vickers_hardness.csv'); fgetl(fid);
while true
  ln = fgetl(fid);
  if ~ischar(ln), break; end
  f = strsplit(ln, ',');
  sheet{end+1, 1} = f{2}; nm(end+1, 1) = str2double(f{4}); val(end+1, 1) = str2double(f{5});
end
fclose(fid);

ok = 0;
for s = 1:6
  gen = a(s) + b(s) * z((s-1)*200 + (1:200));
  gen = round(10 * gen) / 10;
  idx = strcmp(sheet, sheets{s});
  pub = nan(200, 1);
  pub(nm(idx)) = val(idx);
  k = nnz(abs(gen - pub) < 1e-9);
  fprintf('%s: %g + %g*randn, draws %d-%d: %d of 200 cells reproduced\n', ...
          sheets{s}, a(s), b(s), (s-1)*200 + 1, s*200, k);
  ok = ok + k;
end
fprintf('(%s)\n', src);
fprintf('\n%d of 1200 published cells (column ''value'', six sheets) reproduced exactly at one decimal.\n', ok);
if ok ~= 1200
  exit(1);
end
