import Mathlib.GroupTheory.Perm.Fin
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Perm
import Mathlib.Tactic.Linarith

/- Left orders. Use ranks starting at zero. Relabel selectors by first
   taking the unmatched ones and then the matched ones. -/
open Equiv Finset
namespace Scenario
noncomputable section

abbrev Choices (b m : ℕ) := (Fin (b-m) → Perm (Fin b)) × (Fin m → Perm (Fin (b-1)))
abbrev Selectors (b m : ℕ) := Fin (b-m) ⊕ Fin m

theorem number (b m : ℕ) :
    Fintype.card (Choices b m) = b.factorial^(b-m) * (b-1).factorial^m := by
  simp only [Choices, Fintype.card_prod, Fintype.card_fun, Fintype.card_perm, Fintype.card_fin]

variable {n m : ℕ} (mate : Fin m → Fin (n+1))

def ranks (p : Choices (n+1) m) : Selectors (n+1) m → Perm (Fin (n+1))
  | .inl i => p.1 i
  | .inr i => (Perm.decomposeFin.symm (mate i, p.2 i)).symm

theorem first (p : Choices (n+1) m) (i : Fin m) :
    ranks mate p (.inr i) (mate i) = 0 := by
  simp [ranks, Equiv.symm_apply_eq, Perm.decomposeFin_symm_apply_zero]

theorem ranks_injective : Function.Injective (ranks mate) := by
  intro p q h
  apply Prod.ext
  · funext i
    exact congrFun h (.inl i)
  · funext i
    have he := congrArg Equiv.symm (congrFun h (.inr i))
    simp only [ranks, symm_symm] at he
    exact congrArg Prod.snd (Perm.decomposeFin.symm.injective he)

private theorem inversion {p q : Perm (Fin n)} (h : p ≠ q) :
    ∃ a b, p a < p b ∧ q b < q a := by
  by_contra! hn
  have forward : StrictMono (fun i => q (p.symm i)) := by
    intro a b lt
    refine lt_of_le_of_ne (hn _ _ (by simpa using lt)) ?_
    intro he
    exact lt.ne (p.symm.injective (q.injective he))
  have back : StrictMono (fun i => p (q.symm i)) := by
    intro a b lt
    by_contra! hf
    have le := forward.monotone hf
    simp only [symm_apply_apply, apply_symm_apply] at le
    exact (not_le.mpr lt) le
  apply h
  ext i
  exact le_antisymm (by simpa using forward.le_apply (x := p i))
    (by simpa using back.le_apply (x := q i))

variable {I : Type} [Fintype I]

def later (p : Perm (Fin n)) (a b : Fin n) := if p a < p b then b else a

def term (p : I → Perm (Fin n)) (x : I → Fin n → ℝ) (y : Fin n → Fin n → ℝ)
    (a b : Fin n) : ℝ :=
  if a = b then 0 else y a b - ∑ i, x i (later (p i) a b)

def overlap (x : I → Fin n → ℝ) (y : Fin n → Fin n → ℝ) : Prop :=
  ∀ a b, a ≠ b → y a b ≤ ∑ i, min (x i a) (x i b)

def orderScore (p : I → Perm (Fin n)) (x : I → Fin n → ℝ) (y : Fin n → Fin n → ℝ) : ℝ :=
  ∑ a, ∑ b, term p x y a b

theorem term_le (p : I → Perm (Fin n)) (x : I → Fin n → ℝ) (y : Fin n → Fin n → ℝ)
    (h : overlap x y) (a b : Fin n) : term p x y a b ≤ 0 := by
  unfold term
  split
  · exact le_rfl
  next ne =>
    apply sub_nonpos.mpr
    apply (h a b ne).trans
    refine sum_le_sum fun i _ => ?_
    unfold later
    split
    · exact min_le_right _ _
    exact min_le_left _ _

theorem order_le (p : I → Perm (Fin n)) (x : I → Fin n → ℝ) (y : Fin n → Fin n → ℝ)
    (h : overlap x y) : orderScore p x y ≤ 0 :=
  sum_nonpos fun a _ => sum_nonpos fun b _ => term_le p x y h a b

variable [DecidableEq I]

def chosen (i : I) (z : Fin n → ℝ) (j : I) (a : Fin n) : ℝ :=
  if j = i then z a else 0

def pairs (z : Fin n → ℝ) (a b : Fin n) := z a * z b

def initial (p : Perm (Fin n)) (k a : Fin n) : ℝ := if p a ≤ k then 1 else 0

private theorem on_word (p : I → Perm (Fin n)) (i : I) (z : Fin n → ℝ) (a b : Fin n) :
    term p (chosen i z) (pairs z) a b =
      if a = b then 0 else z a * z b - z (later (p i) a b) := by
  simp [term, chosen, pairs]

theorem zero_prefix (p : I → Perm (Fin n)) (i : I) (k : Fin n) :
    let z := initial (p i) k
    orderScore p (chosen i z) (pairs z) = 0 := by
  dsimp only
  refine sum_eq_zero fun a _ => sum_eq_zero fun b _ => ?_
  rw [on_word]
  unfold later initial
  split_ifs <;> norm_num <;> omega

theorem nonpos_word (p : I → Perm (Fin n)) (i : I) (z : Fin n → ℝ)
    (hz : ∀ a, z a = 0 ∨ z a = 1) (a b : Fin n) :
    term p (chosen i z) (pairs z) a b ≤ 0 := by
  rw [on_word]
  unfold later
  rcases hz a with ha|ha <;> rcases hz b with hb|hb <;> split_ifs <;> simp [ha, hb]

/-- A single full-right, initial-left word has zero value in one test
    and strictly negative value in the competing test. -/
theorem distinguish {p q : I → Perm (Fin n)} (ne : p ≠ q) :
    ∃ i k, let z := initial (p i) k
           orderScore p (chosen i z) (pairs z) = 0 ∧ orderScore q (chosen i z) (pairs z) < 0 := by
  obtain ⟨i, hi⟩ : ∃ i, p i ≠ q i := by
    by_contra! h
    exact ne (funext h)
  obtain ⟨a, b, h₁, h₂⟩ := inversion hi
  have hab : a ≠ b := fun h => h₁.ne (congrArg (p i) h)
  let z := initial (p i) (p i a)
  have hz : ∀ j, z j = 0 ∨ z j = 1 := by
    intro j
    unfold z initial
    split <;> simp
  refine ⟨i, p i a, zero_prefix p i _, ?_⟩
  apply sum_neg' (fun j _ => sum_nonpos fun l _ => nonpos_word q i z hz j l)
  refine ⟨a, mem_univ _, sum_neg' (fun l _ => nonpos_word q i z hz a l) ?_⟩
  refine ⟨b, mem_univ _, ?_⟩
  rw [on_word]
  simp [hab, z, initial, later, not_le.mpr h₁, not_lt.mpr h₂.le]

#print axioms number
#print axioms first
#print axioms ranks_injective
#print axioms order_le
#print axioms distinguish

end
end Scenario
