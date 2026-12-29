import Mathlib.Tactic

namespace Polarity

abbrev Word := ℕ → Bool

def miss (S : Set Word) (w : Word) (i j : ℕ) : Prop :=
  w i = true ∧ w j = false ∧ ∃ y ∈ S, y i = false ∧ y j = true ∧
    (∀ t, t < i → y t = w t) ∧ (∀ t, t < j → t ≠ i → w t ≤ y t)

def erase (v : Word) (i : ℕ) : Word := fun t => if t = i then false else v t

/-- A collision at a fixed upper endpoint and mark forces an error at
the smaller of the two erased positions in the other middle word.
The common base here has the mark already restored. -/
theorem upper {S : Set Word} (v : Word) (i l j : ℕ) (lt : i < l) (ij : i < j)
    (bit : v i = true) (low : v j = false)
    (alt : ∃ y ∈ S, y j = true ∧ ∀ t, t < j → y t = erase v i t) :
    miss S (erase v l) i j := by
  obtain ⟨y, mem, high, pre⟩ := alt
  refine ⟨by simp [erase, lt.ne, bit], ?_, y, mem, ?_, high, ?_, ?_⟩
  · simp [erase, low]
  · rw [pre i ij]; simp [erase]
  · intro t ti
    rw [pre t (ti.trans ij)]
    simp [erase, ti.ne, (ti.trans lt).ne]
  · intro t tj ne
    rw [pre t tj]
    by_cases eq : t = l
    · rw [eq]; simp only [erase, if_pos rfl]; exact Bool.false_le _
    · simp [erase, eq, ne]

/-- The total cost of the d smallest error counts scales with d.
The displayed hypothesis is the order property of the chosen set. -/
theorem cheapest {ι : Type} [DecidableEq ι] (A D : Finset ι) (e : ι → ℕ)
    (sub : D ⊆ A) (cheap : ∀ x ∈ D, ∀ y ∈ A \ D, e x ≤ e y) :
    A.card * (∑ x ∈ D, e x) ≤ D.card * ∑ y ∈ A, e y := by
  have aux : (∑ _y ∈ A \ D, ∑ x ∈ D, e x) ≤ (∑ y ∈ A \ D, ∑ _x ∈ D, e y) :=
    Finset.sum_le_sum fun y hy => Finset.sum_le_sum fun x hx => cheap x hx y hy
  simp only [Finset.sum_const, smul_eq_mul, ← Finset.mul_sum] at aux
  have split := Finset.sum_sdiff sub (f := e)
  have card := Finset.card_sdiff_add_card_eq_card sub
  calc
    _ = ((A \ D).card + D.card) * (∑ x ∈ D, e x) := by rw [card]
    _ ≤ D.card * ((∑ y ∈ A \ D, e y) + ∑ x ∈ D, e x) := by
      rw [add_mul, mul_add]
      exact Nat.add_le_add_right aux _
    _ = _ := by rw [split]

/-- Write a = u^4 and d = u^3. Global variation averaged over d
coordinates has order N*d*sqrt a. The counted triples have order
G*a*d^2. Hence the bound from sampling and the error loss both
give u^(-5), not the stronger power from ignoring the label range. -/
theorem balance (u G N bad C : ℝ) (hu : 0 < u)
    (squares : G * (u^4*(u^3)^2) ≤ C*N*(u^3*u^2))
    (loss : bad * (u^4)^2 ≤ C*N*u^3) :
    (G+bad)*u^5 ≤ 2*C*N := by
  have g : G*u^5 ≤ C*N := by
    apply le_of_mul_le_mul_right _ (show 0 < u^5 by positivity)
    linarith only [squares]
  have b : bad*u^5 ≤ C*N := by
    apply le_of_mul_le_mul_right _ (show 0 < u^3 by positivity)
    linarith only [loss]
  linarith

/-- A left site keeps at least b future partners throughout its interval. -/
theorem interval {a cut b : ℕ} {s : Finset ℕ} (later : ∀ q ∈ s, a < q)
    (room : cut - a + b ≤ s.card) :
    b ≤ (s.filter (fun q => cut < q)).card := by
  have sub : s.filter (fun q => ¬ cut < q) ⊆ Finset.Ioc a cut := by
    intro q h
    obtain ⟨m, le⟩ := Finset.mem_filter.mp h
    exact Finset.mem_Ioc.mpr ⟨later q m, Nat.le_of_not_lt le⟩
  have bd := Finset.card_le_card sub
  rw [Nat.card_Ioc] at bd
  have both := Finset.filter_card_add_filter_neg_card_eq_card (s := s) (fun q => cut < q)
  omega

#print axioms upper
#print axioms cheapest
#print axioms balance
#print axioms interval
end Polarity
