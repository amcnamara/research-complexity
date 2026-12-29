import Mathlib.Data.Nat.Basic
import Mathlib.Data.Finset.Card

namespace Hidden

/-- On three incidences, the only possible exception to a short
    generator is the all-ones vector. -/
theorem shortSpan (mem gen : (Bool × Bool × Bool) → Prop)
    (z : gen (false, false, false))
    (short : ∀ a, mem a → a ≠ (false,false,false) → a ≠ (true,true,true) → gen a)
    (add : ∀ a b c, mem (true,true,true) → mem (a,b,c) → mem (!a,!b,!c))
    (pair : ∀ a b c, gen (a,b,c) → gen (!a,!b,!c) → gen (true,true,true))
    (existsShort : ∃ a, mem a ∧ a ≠ (false,false,false) ∧ a ≠ (true,true,true)) :
    ∀ x, mem x → gen x := by
  intro x hx
  by_cases zero : x = (false,false,false)
  · exact zero.symm ▸ z
  by_cases full : x = (true,true,true)
  · subst x
    obtain ⟨⟨a,b,c⟩,hm,hn,ht⟩ := existsShort
    refine pair a b c (short _ hm hn ht) (short _ (add a b c hx hm) ?_ ?_)
    · intro eq
      apply ht
      simpa using eq
    · intro eq
      apply hn
      simpa using eq
  exact short _ hx zero full

variable {V : Type}

def stage (ok : V → Prop) (edge unit : V → V → Prop) : ℕ → V → Prop
  | 0, v => ok v
  | n+1, v => stage ok edge unit n v ∧
    ∀ u, edge v u → unit v u ∨ stage ok edge unit n u

theorem keep (ok : V → Prop) (edge unit : V → V → Prop) (region : V → Prop)
    (inside : ∀ v, region v → ok v)
    (boundary : ∀ v u, region v → edge v u → ¬region u → unit v u)
    (n : ℕ) : ∀ v, region v → stage ok edge unit n v := by
  induction n with
  | zero => exact inside
  | succ n ih =>
    intro v hv
    refine ⟨ih v hv, ?_⟩
    intro u he
    by_cases hu : region u
    · exact .inr (ih u hu)
    · exact .inl (boundary v u hv he hu)

/-- All projected positives pass. The second premise is the
    conditional cancellation argument for the one possible defect. -/
theorem accept (zero guard span : V → Prop) (proj : Prop)
    (unique : ∀ d, guard d → ∀ v, v ≠ d → zero v)
    (path : ∀ d, guard d → ¬zero d → proj → span d)
    (yes : proj) :
    (∀ v, zero v) ∨ (¬∃ v, guard v) ∨ ∃ v, guard v ∧ span v := by
  by_cases g : ∃ v, guard v
  · obtain ⟨d,hd⟩ := g
    by_cases z : zero d
    · left
      intro v
      by_cases eq : v = d
      · exact eq.symm ▸ z
      exact unique d hd v eq
    exact .inr (.inr ⟨d,hd,path d hd z yes⟩)
  exact .inr (.inl g)

#print axioms shortSpan
#print axioms keep
#print axioms accept
end Hidden
