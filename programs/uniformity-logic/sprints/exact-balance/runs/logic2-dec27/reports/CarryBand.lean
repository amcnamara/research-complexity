import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.NormNum

/- Repeated carry vectors in a rectangle and reconstruction from column support.
   The row-sum equations and extraction of columns are separate hypotheses. -/
namespace CarryBand

inductive Totals (x : ℕ) : ℕ → ℕ → ℕ → Prop where
  | start : Totals x 0 0 x
  | up {d t y} : Totals x d t y → Totals x (d+1) t (2*y)
  | down {d t y z} : Totals x d t y → y = 3*z → Totals x d (t+1) z

theorem endpoints {x y d t : ℕ} (steps : Totals x d t y) :
    2^d*x = 3^t*y := by
  induction steps with
  | start => simp
  | up _ ih =>
    rw [pow_succ, Nat.mul_comm _ 2, Nat.mul_assoc, ih, Nat.mul_left_comm]
  | down _ he ih =>
    rw [ih, he, pow_succ, Nat.mul_assoc]

theorem gap {a b x y w : ℕ} (cop : a.Coprime b)
    (balance : a*x = b*y) (hx : 0 < x) (hy : 0 < y)
    (ux : x ≤ 6*w) (uy : y ≤ 6*w) : max a b ≤ 6*w := by
  have ha : a ∣ y := cop.dvd_of_dvd_mul_left (balance ▸ dvd_mul_right a x)
  have hb : b ∣ x := cop.symm.dvd_of_dvd_mul_left (balance.symm ▸ dvd_mul_right b y)
  exact max_le ((Nat.le_of_dvd hy ha).trans uy) ((Nat.le_of_dvd hx hb).trans ux)

theorem distinct {V : Type} (key : ℕ → V) (d t w : ℕ)
    (small : 6*w < max (2^d) (3^t))
    (sum : ∀ i j, i < j → j ≤ w → key i = key j →
      ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x ≤ 6*(j-i) ∧ y ≤ 6*(j-i) ∧
        Totals x d t y) :
    ∀ i j, i ≤ w → j ≤ w → key i = key j → i = j := by
  have never (i j : ℕ) (h : i < j) (hj : j ≤ w) (he : key i = key j) : False := by
    obtain ⟨x,y,hx,hy,ux,uy,e⟩ := sum i j h hj he
    have cop : Nat.Coprime (2^d) (3^t) := by
      exact ((show Nat.Coprime 2 3 by decide).pow_left d).pow_right t
    have := gap cop (endpoints e) hx hy ux uy
    omega
  intro i j hi hj he
  rcases lt_trichotomy i j with h|h|h
  · exact (never i j h hj he).elim
  · exact h
  · exact (never j i h hi he.symm).elim

theorem reconstruct {V C : Type} (key : ℕ → V) (left right : C → V)
    (a b : ℕ → C) (w : ℕ)
    (inj : ∀ i j, i ≤ w → j ≤ w → key i = key j → i = j)
    (al : ∀ i, i < w → left (a i) = key i)
    (ar : ∀ i, i < w → right (a i) = key (i+1))
    (chain : ∀ i, i+1 < w → right (b i) = left (b (i+1)))
    (ab : ∀ i, i < w → ∃ j, j < w ∧ a i = b j)
    (ba : ∀ j, j < w → ∃ i, i < w ∧ b j = a i) :
    ∀ i, i < w → a i = b i := by
  intro i
  induction i with
  | zero =>
    intro hw
    obtain ⟨j,hj,e⟩ := ab 0 hw
    cases j with
    | zero => exact e
    | succ t =>
      obtain ⟨q,hq,eq⟩ := ba t (by omega)
      have bad : key (q+1) = key 0 := by
        rw [← ar q hq, ← eq, chain t hj, ← e, al 0 hw]
      have := inj (q+1) 0 hq (by omega) bad
      omega
  | succ i ih =>
    intro hw
    have hi : i < w := by omega
    obtain ⟨q,hq,eq⟩ := ba (i+1) hw
    have step : key (i+1) = key q := by
      rw [← ar i hi, ih hi, chain i hw, eq, al q hq]
    have h := inj (i+1) q (by omega) (by omega) step
    exact (congrArg a h).trans eq.symm

#print axioms endpoints
#print axioms gap
#print axioms distinct
#print axioms reconstruct
end CarryBand
