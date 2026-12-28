import Frames
import Mathlib.Data.Nat.ModEq

/-! A fixed extra area separates two competing framed indices.
The height u is one plus the index, and L is the old stretch. -/
namespace Extra
open Deadline

def A (L d u : ℕ) := (L * ((u+1)^d + 2*u + 1) + 1)^2

variable {L d k R H X Q S Z x y u v : ℕ}

theorem residue (h : Q ∣ x) : A L d x ≡ A L d 0 [MOD Q] := by
  have z := h.modEq_zero_nat
  exact (((((((z.add_right 1).pow d).add (z.mul_left 2)).add_right 1).mul_left L).add_right 1).pow 2)

private lemma bounds (hL : 0 < L) (hd : 2 ≤ d) (hk : k+1 = 2*d)
    (hx : 0 < x) (cap : x ≤ X) :
    L^2*x^(k+1) ≤ A L d x ∧ A L d x ≤ L^2*(x^(k+1)+coeff k * X^k) := by
  have low := Nat.pow_le_pow_left (show x ≤ x+1 by omega) d
  have hi := (leading hd hk cap).2
  rw [cost, if_neg (by omega : x ≠ 0)] at hi
  constructor
  · rw [hk, mul_comm 2 d, pow_mul, ← mul_pow]
    exact Nat.pow_le_pow_left (by
      have := Nat.mul_le_mul_left L low
      simp only [mul_add]
      omega) 2
  · refine le_trans ?_ (Nat.mul_le_mul_left (L^2) hi)
    unfold A area
    rw [← mul_pow]
    apply Nat.pow_le_pow_left
    simp only [mul_add, mul_one]
    omega

private lemma total (hL : 0 < L) (hd : 2 ≤ d) (hk : k+1 = 2*d)
    (hh : H ≤ X) (hx : 0 < x) (hy : 0 < y) (ltx : x < H) (lty : y < H)
    (eq : A L d x + A L d y = A L d H + R) :
    H^(k+1) ≤ x^(k+1)+y^(k+1)+2*(coeff k*X^k) ∧
    x^(k+1)+y^(k+1) ≤ H^(k+1)+coeff k*X^k+R := by
  have bx := bounds hL hd hk hx (show x ≤ X by omega)
  have by' := bounds hL hd hk hy (show y ≤ X by omega)
  have bt := bounds hL hd hk (show 0 < H by omega) hh
  have bump : R ≤ L^2*R := Nat.le_mul_of_pos_left _ (by positivity)
  constructor
  · apply Nat.le_of_mul_le_mul_left _ (show 0 < L^2 by positivity)
    rw [show 2*(coeff k*X^k) = coeff k*X^k + coeff k*X^k by omega]
    simp only [mul_add] at bx by' bt ⊢
    omega
  · apply Nat.le_of_mul_le_mul_left _ (show 0 < L^2 by positivity)
    simp only [mul_add] at bx by' bt ⊢
    omega

/-- The rounding argument only needs two retained points. A fixed extra
residue rules out both points being exact at the chosen precision. -/
theorem separate (hL : 0 < L) (hd : 2 ≤ d) (hk : k+1 = 2*d)
    (cap : H ≤ X) (hs : 0 < S) (hH : Q ∣ H)
    (sp : 4 * error k X S < Q^(k+1)) (large : 3 * (coeff k * X^k) < Z * Q^k)
    (r0 : A L d 0 < R) (rQ : R < Q) (qX : Q ≤ X)
    (hx : 0 < x) (hy : 0 < y)
    (px : Point H X S Q Z x u) (py : Point H X S Q Z y v) :
    A L d x + A L d y ≠ A L d H + R := by
  intro eq
  obtain ⟨lo, hi⟩ := total hL hd hk cap hx hy px.lt py.lt eq
  have rt : R ≤ coeff k * X^k := calc
    R ≤ X := by omega
    _ = X^1 := (pow_one X).symm
    _ ≤ X^k := Nat.pow_le_pow_right (by omega) (by omega)
    _ ≤ coeff k * X^k := Nat.le_mul_of_pos_left _ (by unfold coeff; positivity)
  have e : coeff k * X^k ≤ coeff k * S * X^k :=
    Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_right _ hs)
  have cx := le_trans (le_of_lt px.lt) cap
  have cy := le_trans (le_of_lt py.lt) cap
  have a := perturb px.cap cx px.up k
  have b := perturb cx px.cap px.down k
  have c := perturb py.cap cy py.up k
  have f := perturb cy py.cap py.down k
  unfold error at sp
  rw [add_mul, add_mul] at sp
  have eg : u^(k+1)+v^(k+1) = H^(k+1) :=
    gridEq (dvd_add (pow_dvd_pow_of_dvd px.grid _) (pow_dvd_pow_of_dvd py.grid _))
      (pow_dvd_pow_of_dvd hH _) (by omega) (by omega)
  have hu : u ≠ 0 := by
    intro h
    rw [h, zero_pow (by omega : k+1 ≠ 0), zero_add] at eg
    exact py.misses ((pow_left_inj₀ (Nat.zero_le _) (Nat.zero_le _) (by omega : k+1 ≠ 0)).mp eg)
  have hv : v ≠ 0 := by
    intro h
    rw [h, zero_pow (by omega : k+1 ≠ 0), add_zero] at eg
    exact px.misses ((pow_left_inj₀ (Nat.zero_le _) (Nat.zero_le _) (by omega : k+1 ≠ 0)).mp eg)
  obtain ⟨_, lx, dx⟩ := px.retained hu
  obtain ⟨_, ly, dy⟩ := py.retained hv
  have ax := Nat.pow_le_pow_left lx (k+1)
  have ay := Nat.pow_le_pow_left ly (k+1)
  have ux : u = x := dx.resolve_right (fun h => by
    have := loss (k := k) (Nat.le_of_dvd (Nat.pos_of_ne_zero hu) px.grid) h
    omega)
  have vy : v = y := dy.resolve_right (fun h => by
    have := loss (k := k) (Nat.le_of_dvd (Nat.pos_of_ne_zero hv) py.grid) h
    omega)
  have ex : A L d x ≡ A L d 0 [MOD Q] := residue (ux ▸ px.grid)
  have ey : A L d y ≡ A L d 0 [MOD Q] := residue (vy ▸ py.grid)
  have et : A L d H ≡ A L d 0 [MOD Q] := residue hH
  have pair := ex.add ey
  rw [eq] at pair
  have bad : R ≡ A L d 0 [MOD Q] := et.add_left_cancel pair
  change R % Q = A L d 0 % Q at bad
  rw [Nat.mod_eq_of_lt rQ, Nat.mod_eq_of_lt (by omega : A L d 0 < Q)] at bad
  omega

/-- Seven intervals suffice for the six marks. The fixed extra area
must lie strictly between the constant coefficient and the grid size. -/
theorem framed {n b : ℕ} (hL : 0 < L) (hd : 2 ≤ d) (hk : k+1 = 2*d)
    (hb : 4*(coeff k+(k+1)) < 2^b) (r0 : A L d 0 < R) (rb : R < 2^b)
    (h : Frame n H) (ho : h.off = 0) (pad : reach k b 7 (n-h.a) ≤ n)
    (f : Frame n x) (g : Frame n y) (hx : x < H) (hy : y < H) :
    A L d x + A L d y ≠ A L d H + R := by
  obtain ⟨t, low, high, clear⟩ :=
    vacant k b 7 (n-h.a) (marks f ++ marks g) (by simp [marks])
  let G := (k+1)*t+b
  have tg : t ≤ G := by
    have := Nat.le_mul_of_pos_left t (by omega : 0 < k+1)
    unfold G
    omega
  have hl : 2*G ≤ n := le_trans high pad
  have room := h.len
  have t0 : 2 ≤ t := by omega
  have dh := dvd_trans (Nat.pow_dvd_pow 2 (by omega : n-t ≤ h.a)) h.deadlineGrid
  have cap : H ≤ 2^n := by
    have bh := h.bounds
    rw [ho, Nat.sub_zero] at bh
    omega
  obtain ⟨u, pu⟩ := rounded h ho f hx t0 tg hl (fun i hi => clear i (by simp [hi]))
  obtain ⟨v, pv⟩ := rounded h ho g hy t0 tg hl (fun i hi => clear i (by simp [hi]))
  obtain ⟨space, large⟩ := margins hb (show G = (k+1)*t+b from rfl) hl
  have bg : b ≤ G := Nat.le_add_left _ _
  have rQ : R < 2^(n-t) := lt_of_lt_of_le rb
    (Nat.pow_le_pow_right (by decide) (by omega : b ≤ n-t))
  have qX := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.sub_le n t)
  exact separate hL hd hk cap (by positivity) dh space large r0 rQ qX f.pos g.pos pu pv

#print axioms separate
#print axioms framed
end Extra
