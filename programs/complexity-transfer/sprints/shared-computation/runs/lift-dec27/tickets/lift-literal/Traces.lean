import Mathlib.Data.Nat.Sqrt
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A trace is a walk of edge indices, numbered from time 0. Equal successive
indices and returns to earlier indices are allowed. We use only the bound
on an upward step. The graph interpretation is given in proof.md.
-/
namespace LiteralTraces

def Steps (f : ℕ → ℕ) (n : ℕ) : Prop := ∀ i < n, f (i+1) ≤ f i + 1

theorem hit {f : ℕ → ℕ} {a b x : ℕ} (step : Steps f b)
    (order : a ≤ b) (left : f a ≤ x) (right : x ≤ f b) :
    ∃ i, a ≤ i ∧ i ≤ b ∧ f i = x ∧ ∀ j, a ≤ j → j < i → f j < x := by
  classical
  have ex : ∃ i, a ≤ i ∧ x ≤ f i := ⟨b, order, right⟩
  let i := Nat.find ex
  have hi : a ≤ i ∧ x ≤ f i := Nat.find_spec ex
  have hib : i ≤ b := Nat.find_min' ex ⟨order, right⟩
  have before : ∀ j, a ≤ j → j < i → f j < x :=
    fun j h lt => Nat.lt_of_not_ge (fun ge => Nat.find_min ex lt ⟨h, ge⟩)
  refine ⟨i, hi.1, hib, ?_, before⟩
  by_cases h : a = i
  · rw [h] at left
    omega
  have prev := before (i-1) (by omega) (by omega)
  have inc := step (i-1) (by omega)
  rw [Nat.sub_add_cancel (by omega : 1 ≤ i)] at inc
  omega

/-- With two possible (index, letter) pairs at each time, two of any
three walks must use the same letter at a given source position. -/
theorem two_letters {α : Type*} (f g h : ℕ → ℕ) (u v w : ℕ → α)
    (n L : ℕ) (fs : Steps f n) (gs : Steps g n) (hs : Steps h n)
    (first : f 0 = 1 ∧ g 0 = 1 ∧ h 0 = 1)
    (last : f n = L ∧ g n = L ∧ h n = L)
    (slots : ∀ i ≤ n, (f i = g i ∧ u (f i) = v (g i)) ∨
      (f i = h i ∧ u (f i) = w (h i)) ∨ (g i = h i ∧ v (g i) = w (h i)))
    (k : ℕ) (lo : 1 ≤ k) (hi : k ≤ L) :
    u k = v k ∨ u k = w k ∨ v k = w k := by
  let m := fun i => if f i = g i then f i else h i
  have pair (i) (le : i ≤ n) :
      (f i = m i ∧ g i = m i ∧ u (m i) = v (m i)) ∨
      (f i = m i ∧ h i = m i ∧ u (m i) = w (m i)) ∨
      (g i = m i ∧ h i = m i ∧ v (m i) = w (m i)) := by
    rcases slots i le with ⟨fg,e⟩|⟨fh,e⟩|⟨gh,e⟩
    · left
      simpa [m, fg] using e
    · right; left
      have me : m i = h i := by simp [m, fh]
      simpa [me, fh] using e
    · right; right
      have me : m i = h i := by simp only [m]; split <;> omega
      simpa [me, gh] using e
  have ms : Steps m n := by
    intro i lt
    have a := fs i lt
    have b := gs i lt
    have c := hs i lt
    rcases pair i (by omega) with p|p|p <;>
      rcases pair (i+1) lt with q|q|q <;> omega
  have fromLeft : m 0 ≤ k := by simp [m, first.1, first.2.1, lo]
  have toRight : k ≤ m n := by simp [m, last.1, last.2.1, hi]
  obtain ⟨i, _, hin, e, _⟩ := hit ms (Nat.zero_le n) fromLeft toRight
  rw [← e]
  rcases pair i hin with p|p|p
  · exact .inl p.2.2
  · exact .inr (.inl p.2.2)
  · exact .inr (.inr p.2.2)

/-- End at the first q. Start at the last p preceding that end. -/
def Window (f : ℕ → ℕ) (p q a b : ℕ) : Prop :=
  a < b ∧ f a = p ∧ f b = q ∧ (∀ i < b, f i < q) ∧
    ∀ i, a < i → i < b → p < f i

theorem extract {f : ℕ → ℕ} {n p q : ℕ} (step : Steps f n)
    (left : f 0 ≤ p) (pq : p < q) (right : q ≤ f n) :
    ∃ a b, b ≤ n ∧ Window f p q a b := by
  obtain ⟨b, _, bn, fb, before⟩ := hit step (Nat.zero_le n) (left.trans pq.le) right
  have reduced : Steps f b := fun i ib => step i (ib.trans_le bn)
  have ex : ∃ r, r ≤ b ∧ f (b-r) ≤ p := ⟨b, le_rfl, by simpa using left⟩
  let r := Nat.find ex
  have hr : r ≤ b ∧ f (b-r) ≤ p := Nat.find_spec ex
  have ab : b-r < b := by
    by_contra! h
    rw [show b-r = b by omega] at hr
    omega
  have mid (i : ℕ) (ai : b-r < i) (ib : i ≤ b) : p < f i := by
    apply Nat.lt_of_not_ge
    intro small
    exact Nat.find_min ex (show b-i < r by omega)
      ⟨by omega, by rwa [show b-(b-i) = i by omega]⟩
  have inc := reduced _ ab
  have gt := mid (b-r+1) (by omega) ab
  exact ⟨b-r, b, bn, ab, by omega, fb, fun i => before i (Nat.zero_le i),
    fun i ai ib => mid i ai ib.le⟩

/-- Both walks traverse the whole directed chain of k edges, starting
at times z and w. Only source indices have to coincide. -/
def Aligned (f h : ℕ → ℕ) (z w k : ℕ) : Prop :=
  ∀ r < k, f (z+r) = h (w+r)

theorem Aligned.symm {f h : ℕ → ℕ} {z w k : ℕ} (c : Aligned f h z w k) :
    Aligned h f w z k := fun i ik => (c i ik).symm

section
variable {f h : ℕ → ℕ} {z w k i j p q a b d e : ℕ}

private theorem start_le (x : Window f p q a b) (y : Window h p q d e)
    (chain : Aligned f h z w k) (st : z+i = a) (st' : w+j = d) (jk : j < k) :
    j ≤ i := by
  by_contra! ij
  have later : f (z+j) = p := (chain j jk).trans (st' ▸ y.2.1 : h (w+j) = p)
  have atEnd : b ≤ z+j := by
    by_contra! early
    have bad := x.2.2.2.2 (z+j) (by omega) early
    omega
  have ab := x.1
  have de := y.1
  have same := chain (b-z) (by omega)
  rw [show z+(b-z) = b by omega, x.2.2.1] at same
  have small := y.2.2.2.1 (w+(b-z)) (by omega)
  omega

theorem start_unique (x : Window f p q a b) (y : Window h p q d e)
    (chain : Aligned f h z w k) (st : z+i = a) (st' : w+j = d)
    (ik : i < k) (jk : j < k) : i = j :=
  Nat.le_antisymm (start_le y x chain.symm st' st ik) (start_le x y chain st st' jk)

theorem end_unique (x : Window f p q a b) (y : Window h p q d e)
    (chain : Aligned f h z w k) (en : z+i = b) (en' : w+j = e)
    (ik : i < k) (jk : j < k) : i = j := by
  rcases lt_trichotomy i j with lt|eq|gt
  · have same := chain i ik
    rw [en, x.2.2.1] at same
    have small := y.2.2.2.1 (w+i) (by omega)
    omega
  · exact eq
  · have same := chain j jk
    rw [en', y.2.2.1] at same
    have small := x.2.2.2.1 (z+j) (by omega)
    omega
end

private theorem dyadic (j : ℕ) (hj : 8 ≤ j) : 18+8*(j+1) ≤ 2^j := by
  induction j, hj using Nat.le_induction with
  | base => decide
  | succ j _ ih => rw [Nat.pow_succ]; omega

/-- Number of endpoint candidates in a child instance. -/
theorem endpoint_budget (L : ℕ) (big : 2^18 ≤ L.sqrt) :
    1000*L^2 ≤ 2^(L.sqrt-8).sqrt := by
  let s := L.sqrt
  let u := (s-8).sqrt
  have us : 256 ≤ u := Nat.le_sqrt.mpr (by dsimp [s]; omega)
  have sBound : s+1 ≤ (2*u)^2 := by
    have h : s-8 ≤ u*u + u + u := Nat.sqrt_le_add (s-8)
    have su : s ≤ u*u+u+u+8 := by omega
    nlinarith [Nat.mul_le_mul_right u us]
  have lBound : L ≤ (2*u)^4 := calc
    L ≤ (s+1)^2 := (Nat.lt_succ_sqrt' L).le
    _ ≤ ((2*u)^2)^2 := Nat.pow_le_pow_left sBound _
    _ = _ := by ring
  let j := Nat.log 2 u
  have jm : 8 ≤ j := Nat.le_log_of_pow_le (by decide) (by exact us)
  have ub : u ≤ 2^(j+1) := (Nat.lt_pow_succ_log_self (by decide : 1 < 2) u).le
  have jb : 18+8*(j+1) ≤ u :=
    (dyadic j jm).trans (Nat.pow_log_le_self 2 (by omega : u ≠ 0))
  calc
    1000 * L^2 ≤ 2^10 * ((2*u)^4)^2 :=
      Nat.mul_le_mul (by decide) (Nat.pow_le_pow_left lBound _)
    _ = 2^18 * u^8 := by ring
    _ ≤ 2^18 * (2^(j+1))^8 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left ub _)
    _ = 2^(18+8*(j+1)) := by rw [Nat.mul_comm 8, Nat.pow_add 2 18, Nat.pow_mul]
    _ ≤ 2^u := Nat.pow_le_pow_right (by decide) jb

/-- R L B m means there is a witness of length L with at most B choices of
each endpoint and cost m. For a low-cost parent, pass to a cheapest child
among s disjoint windows of length s-8, with s the integer square root of L.
The initial forest bound and the extraction of these children are premises. -/
theorem path_cost (R : ℕ → ℕ → ℕ → Prop) (g : ℕ)
    (forest : ∀ L B m, R L B m → 16 ≤ L → B ≤ 2^L.sqrt → g ≤ m)
    (cut : ∀ L B m, R L B m → 2^18 ≤ L.sqrt → B ≤ 2^L.sqrt → m < g*L →
      ∃ B' m', R (L.sqrt-8) B' m' ∧ B' ≤ 1000*L^2 ∧ L.sqrt*m' ≤ m)
    (L B m : ℕ) (witness : R L B m) (len : 16 ≤ L) (few : B ≤ 2^L.sqrt) :
    g*(L+L.sqrt) ≤ 2^37*m := by
  induction L using Nat.strong_induction_on generalizing B m with
  | h L ih =>
    by_cases big : 2^18 ≤ L.sqrt
    · by_cases cheap : m < g*L
      · obtain ⟨B', m', small, budget, price⟩ := cut L B m witness big few cheap
        let s := L.sqrt
        have lt : s-8 < L := by have := Nat.sqrt_le_self L; dsimp [s]; omega
        have step := ih (s-8) lt B' m' small (by dsimp [s]; omega)
          (budget.trans (endpoint_budget L big))
        have more : 11 ≤ (s-8).sqrt := Nat.le_sqrt.mpr (by dsimp [s]; omega)
        have spare : L+s ≤ s*(s-8+(s-8).sqrt) := calc
          L+s ≤ s*(s+3) := by
            have hL : L ≤ s*s+s+s := Nat.sqrt_le_add L
            nlinarith
          _ ≤ _ := Nat.mul_le_mul_left _ (by omega)
        calc
          g*(L+s) ≤ g*(s*(s-8+(s-8).sqrt)) := Nat.mul_le_mul_left _ spare
          _ = s*(g*(s-8+(s-8).sqrt)) := by ring
          _ ≤ s*(2^37*m') := Nat.mul_le_mul_left _ step
          _ = 2^37*(s*m') := by ring
          _ ≤ 2^37*m := Nat.mul_le_mul_left _ price
      · have h := Nat.mul_le_mul_left g (Nat.sqrt_le_self L)
        rw [Nat.mul_add]
        omega
    · have h := forest L B m witness len few
      have size := Nat.sqrt_lt.mp (Nat.lt_of_not_ge big)
      have bound : L+L.sqrt ≤ 2^37 := by omega
      rw [Nat.mul_comm g]
      exact Nat.mul_le_mul bound h

#print axioms two_letters
#print axioms extract
#print axioms start_unique
#print axioms end_unique
#print axioms endpoint_budget
#print axioms path_cost

end LiteralTraces
