import Mathlib.NumberTheory.FLT.Basic
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The integer separation step for the original clock. The variable x is the
numerical index plus one. A zero argument stands for a missing summand only. -/
namespace Deadline

def area (d x : ℕ) := ((x + 1)^d + 2 * (x + 1))^2

def cost (d x : ℕ) := if x = 0 then 0 else area d x

def coeff (k : ℕ) := (k + 1 + 8) * 2^k

private lemma perturb {x y X S : ℕ} (hx : x ≤ X) (hy : y ≤ X)
    (hxy : x ≤ y + S) (k : ℕ) :
    x^(k+1) ≤ y^(k+1) + (k+1) * S * X^k := by
  induction k with
  | zero => simpa using hxy
  | succ k ih =>
    calc
      x^(k+1+1) = x^(k+1) * x := pow_succ _ _
      _ ≤ (y^(k+1) + (k+1) * S * X^k) * x := Nat.mul_le_mul_right _ ih
      _ ≤ y^(k+1) * (y + S) + (k+1) * S * X^k * X := by
        rw [add_mul]
        exact Nat.add_le_add (Nat.mul_le_mul_left _ hxy) (Nat.mul_le_mul_left _ hx)
      _ ≤ y^(k+1) * y + X^(k+1) * S + (k+1) * S * X^k * X := by
        rw [mul_add]
        exact Nat.add_le_add_right (Nat.add_le_add_left
          (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hy _)) _) _
      _ = y^(k+1+1) + (k+1+1) * S * X^(k+1) := by ring

private lemma leading {d k x X : ℕ} (hd : 2 ≤ d) (hk : k+1 = 2*d) (hx : x ≤ X) :
    x^(k+1) ≤ cost d x ∧ cost d x ≤ x^(k+1) + coeff k * X^k := by
  by_cases h : x = 0
  · simp [h, cost]
  rw [cost, if_neg h]
  have h1 : x+1 ≤ 2*X := by omega
  have expansion :
      area d x = (x+1)^(k+1) + 4 * (x+1)^(d+1) + 4 * (x+1)^2 := by
    rw [hk, mul_comm 2 d, pow_mul]
    unfold area
    ring
  rw [expansion]
  constructor
  · have := Nat.pow_le_pow_left (show x ≤ x+1 by omega) (k+1)
    omega
  · have shift := perturb h1 (show x ≤ 2*X by omega) (le_refl (x+1)) k
    have hi : (x+1)^(d+1) ≤ (2*X)^k :=
      le_trans (Nat.pow_le_pow_right (by omega) (by omega : d+1 ≤ k))
        (Nat.pow_le_pow_left h1 _)
    have lo : (x+1)^2 ≤ (2*X)^k :=
      le_trans (Nat.pow_le_pow_right (by omega) (by omega : 2 ≤ k))
        (Nat.pow_le_pow_left h1 _)
    unfold coeff
    rw [mul_pow] at hi lo shift
    linarith only [shift, hi, lo]

/-- The lower terms force a strict excess if all retained heights are exact. -/
theorem ratio {d x H : ℕ} (hd : 2 ≤ d) (hx : 0 < x) (h : x < H) :
    area d H * x^(2*d) < cost d x * H^(2*d) := by
  have lt : (H+1)*x < (x+1)*H := by linarith
  have cross := Nat.pow_lt_pow_left lt (show d ≠ 0 by omega)
  rw [mul_pow, mul_pow] at cross
  have linear : (H+1)*x^d ≤ (x+1)*H^d := by
    obtain ⟨r, hr⟩ := Nat.exists_eq_add_of_le (show 1 ≤ d by omega)
    rw [hr, pow_add, pow_add, pow_one, pow_one, ← mul_assoc, ← mul_assoc]
    exact Nat.mul_le_mul (le_of_lt lt) (Nat.pow_le_pow_left (le_of_lt h) _)
  have strict : ((H+1)^d + 2*(H+1))*x^d < ((x+1)^d + 2*(x+1))*H^d := by
    linarith only [cross, linear]
  rw [cost, if_neg (by omega : x ≠ 0)]
  unfold area
  rw [mul_comm 2 d, pow_mul, pow_mul, ← mul_pow, ← mul_pow]
  exact Nat.pow_lt_pow_left strict (by decide)

/-- A grid approximation has only three possible forms. A retained point
is strictly below the target before rounding. A proper rounding cannot land
on the target (the delimiter test). -/
structure Point (H X S Q Z x u : ℕ) : Prop where
  lt : x < H
  cap : u ≤ X
  grid : Q ∣ u
  misses : u ≠ H
  up : u ≤ x + S
  down : x ≤ u + S
  retained : u ≠ 0 → 0 < x ∧ x ≤ u ∧ (u = x ∨ x + Z ≤ u)

private lemma gridEq {a b r : ℕ} (ha : r ∣ a) (hb : r ∣ b)
    (h1 : a < b + r) (h2 : b < a + r) : a = b := by
  rcases lt_trichotomy a b with h | h | h
  · have := Nat.le_of_dvd (by omega : 0 < b-a) (Nat.dvd_sub hb ha)
    omega
  · exact h
  · have := Nat.le_of_dvd (by omega : 0 < a-b) (Nat.dvd_sub ha hb)
    omega

def error (k X S : ℕ) := (coeff k + (k+1)) * S * X^k

private lemma estimate {d k H X S Q Z x u : ℕ} (hd : 2 ≤ d)
    (hk : k+1 = 2*d) (cap : H ≤ X) (hs : 0 < S)
    (pt : Point H X S Q Z x u) :
    u^(k+1) ≤ cost d x + error k X S ∧ cost d x ≤ u^(k+1) + error k X S := by
  have hx := le_trans (le_of_lt pt.lt) cap
  obtain ⟨lo, hi⟩ := leading hd hk hx
  have upper := perturb pt.cap hx pt.up k
  have lower := perturb hx pt.cap pt.down k
  have sep : coeff k * X^k ≤ coeff k * S * X^k :=
    Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_right _ hs)
  unfold error
  rw [add_mul, add_mul]
  omega

private lemma exactGrid {d k H X S Q Z x y z u v w : ℕ} (hd : 2 ≤ d)
    (hk : k+1 = 2*d) (cap : H ≤ X) (hs : 0 < S) (hH : Q ∣ H)
    (space : 4 * error k X S < Q^(k+1))
    (px : Point H X S Q Z x u) (py : Point H X S Q Z y v)
    (pz : Point H X S Q Z z w)
    (eq : cost d x + cost d y + cost d z = cost d H) :
    u^(k+1) + v^(k+1) + w^(k+1) = H^(k+1) := by
  have ex := estimate hd hk cap hs px
  have ey := estimate hd hk cap hs py
  have ez := estimate hd hk cap hs pz
  have ez' := leading hd hk cap
  have ec : coeff k * X^k ≤ error k X S := by
    unfold error
    exact Nat.mul_le_mul_right _ (le_trans (by omega : coeff k ≤ coeff k + (k+1))
      (Nat.le_mul_of_pos_right _ hs))
  refine gridEq (dvd_add (dvd_add (pow_dvd_pow_of_dvd px.grid _)
    (pow_dvd_pow_of_dvd py.grid _)) (pow_dvd_pow_of_dvd pz.grid _))
    (pow_dvd_pow_of_dvd hH _) ?_ ?_ <;> omega

private lemma positiveThird {p H u v w : ℕ} (hflt : FermatLastTheoremFor p)
    (hp : p ≠ 0) (hh : H ≠ 0) (hu : u ≠ H) (hv : v ≠ H)
    (eq : u^p + v^p + w^p = H^p) : w ≠ 0 := by
  intro hw
  rw [hw, zero_pow hp, add_zero] at eq
  by_cases a : u = 0
  · rw [a, zero_pow hp, zero_add] at eq
    exact hv ((pow_left_inj₀ (Nat.zero_le _) (Nat.zero_le _) hp).mp eq)
  by_cases b : v = 0
  · rw [b, zero_pow hp, add_zero] at eq
    exact hu ((pow_left_inj₀ (Nat.zero_le _) (Nat.zero_le _) hp).mp eq)
  exact hflt u v H a b hh eq

private lemma loss {x u k Q Z : ℕ} (hQ : Q ≤ u) (h : x + Z ≤ u) :
    x^(k+1) + Z * Q^k ≤ u^(k+1) := by
  calc
    x^(k+1) + Z * Q^k = x * x^k + Z * Q^k := by ring
    _ ≤ x * u^k + Z * u^k := Nat.add_le_add
      (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) _))
      (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hQ _))
    _ = (x + Z) * u^k := by ring
    _ ≤ u * u^k := Nat.mul_le_mul_right _ h
    _ = u^(k+1) := by ring

/-- Exclude two or three smaller indices. Represent a missing third by x = u = 0
(or analogously in either of the other two positions). -/
theorem isolate {d k H X S Q Z x y z u v w : ℕ} (hd : 2 ≤ d)
    (hk : k+1 = 2*d) (flt : FermatLastTheoremFor (k+1))
    (hh : 0 < H) (cap : H ≤ X) (hs : 0 < S) (hH : Q ∣ H)
    (space : 4 * error k X S < Q^(k+1)) (large : 3 * (coeff k * X^k) < Z * Q^k)
    (px : Point H X S Q Z x u) (py : Point H X S Q Z y v)
    (pz : Point H X S Q Z z w) :
    cost d x + cost d y + cost d z ≠ cost d H := by
  intro eq
  have eg := exactGrid hd hk cap hs hH space px py pz eq
  have third := @positiveThird (k+1) H
  have hu := @third v w u flt (by omega) (by omega) py.misses pz.misses (by omega)
  have hv := @third w u v flt (by omega) (by omega) pz.misses px.misses (by omega)
  have hw := @third u v w flt (by omega) (by omega) px.misses py.misses eg
  obtain ⟨ax, bx, cx⟩ := px.retained hu
  obtain ⟨ay, by', cy⟩ := py.retained hv
  obtain ⟨az, bz, cz⟩ := pz.retained hw
  have total : x^(k+1) + y^(k+1) + z^(k+1) + Z*Q^k > H^(k+1) := by
    have hx := (leading hd hk (le_trans (le_of_lt px.lt) cap)).2
    have hy := (leading hd hk (le_trans (le_of_lt py.lt) cap)).2
    have hz := (leading hd hk (le_trans (le_of_lt pz.lt) cap)).2
    have hh' := (leading hd hk cap).1
    omega
  have sx := Nat.pow_le_pow_left bx (k+1)
  have sy := Nat.pow_le_pow_left by' (k+1)
  have sz := Nat.pow_le_pow_left bz (k+1)
  have eu : u = x := cx.resolve_right (fun h => by
    have := loss (k := k) (Nat.le_of_dvd (Nat.pos_of_ne_zero hu) px.grid) h
    omega)
  have ev : v = y := cy.resolve_right (fun h => by
    have := loss (k := k) (Nat.le_of_dvd (Nat.pos_of_ne_zero hv) py.grid) h
    omega)
  have ew : w = z := cz.resolve_right (fun h => by
    have := loss (k := k) (Nat.le_of_dvd (Nat.pos_of_ne_zero hw) pz.grid) h
    omega)
  rw [eu, ev, ew, hk] at eg
  have strict := Nat.add_lt_add (Nat.add_lt_add (ratio hd ax px.lt) (ratio hd ay py.lt))
    (ratio hd az pz.lt)
  rw [← mul_add, ← mul_add, eg, ← add_mul, ← add_mul, eq] at strict
  rw [cost, if_neg (by omega : H ≠ 0)] at strict
  exact (Nat.lt_irrefl _) strict

#print axioms isolate

/-- The two margins required in isolate hold on one empty interval (t,2G]. -/
theorem margins {k B t L G : ℕ} (hb : 4 * (coeff k + (k+1)) < 2^B)
    (hg : G = (k+1)*t+B) (hl : 2*G ≤ L) :
    4 * error k (2^L) (2^(L-G)) < (2^(L-t))^(k+1) ∧
    3 * (coeff k * (2^L)^k) < 2^(G-t) * (2^(L-t))^k := by
  have ht : t ≤ G := by
    have := Nat.le_mul_of_pos_left t (by omega : 0 < k+1)
    omega
  have le₁ := Nat.sub_add_cancel (by omega : G ≤ L)
  have le₂ := Nat.sub_add_cancel (by omega : t ≤ L)
  have le₃ := Nat.sub_add_cancel ht
  have hmul := congrArg (fun r => r*k) le₂
  have e₁ : B + (L-G) + L*k = (L-t)*(k+1) := by
    linarith only [le₁, le₂, hmul, hg]
  have e₂ : B + L*k = (G-t) + (L-t)*k := by
    linarith only [le₃, hmul, hg]
  constructor
  · calc
      4 * error k (2^L) (2^(L-G)) =
          4 * (coeff k + (k+1)) * 2^(L-G) * (2^L)^k := by unfold error; ring
      _ < 2^B * 2^(L-G) * (2^L)^k :=
        Nat.mul_lt_mul_of_pos_right (Nat.mul_lt_mul_of_pos_right hb (by positivity))
          (by positivity)
      _ = (2^(L-t))^(k+1) := by rw [← pow_mul, ← pow_mul, ← pow_add, ← pow_add, e₁]
  · calc
      3 * (coeff k * (2^L)^k) = 3 * coeff k * (2^L)^k := by ring
      _ < 2^B * (2^L)^k := Nat.mul_lt_mul_of_pos_right (by omega) (by positivity)
      _ = 2^(G-t) * (2^(L-t))^k := by rw [← pow_mul, ← pow_mul, ← pow_add, ← pow_add, e₂]

#print axioms margins
end Deadline
