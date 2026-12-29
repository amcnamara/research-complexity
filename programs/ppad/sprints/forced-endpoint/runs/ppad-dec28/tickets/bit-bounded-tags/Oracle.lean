import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

/-! Abstract parts of the oracle argument. Each finite event has enough
reversible changes of hidden order. Computations are deterministic finite
decision trees. Accepted lists are finite sets of canonical words. -/
namespace HiddenOrder

-- No independence of the bad events is assumed.
theorem escape {S E R : Type} [Fintype S] [Nonempty S] [Fintype E] [Fintype R]
    (bad : S → E → Prop) (change : E → S → R → S) (undo : E → S → S × R)
    (rev : ∀ s e r, bad s e → undo e (change e s r) = (s, r))
    (h : Fintype.card E < Fintype.card R) : ∃ s, ∀ e, ¬bad s e := by
  classical
  by_contra! no
  choose event hit using no
  let encode : S × R → S × E := fun z => (change (event z.1) z.1 z.2, event z.1)
  let decode : S × E → S × R := fun z => undo z.2 z.1
  have left : Function.LeftInverse decode encode := by
    rintro ⟨s, r⟩
    exact rev s (event s) r (hit s)
  have le := Fintype.card_le_of_injective _ left.injective
  rw [Fintype.card_prod, Fintype.card_prod] at le
  exact Nat.not_lt_of_ge le (Nat.mul_lt_mul_of_pos_left h (Fintype.card_pos (α := S)))

-- A decision tree may query either raw cells or whole list replies.
inductive Tree (Q A D : Type) where
  | stop (result : D)
  | ask (q : Q) (next : A → Tree Q A D)

namespace Tree
variable {Q A D : Type}

def eval (a : Q → A) : Tree Q A D → D
  | stop d => d
  | ask q next => eval a (next (a q))

def visits (a : Q → A) (u : Q) : Tree Q A D → Prop
  | stop _ => False
  | ask q next => u = q ∨ visits a u (next (a q))

-- Equal prefix answers imply that the first differing query lies on both paths.
theorem divergence (t : Tree Q A D) (a b : Q → A) (ne : eval a t ≠ eval b t) :
    ∃ q, visits a q t ∧ visits b q t ∧ a q ≠ b q := by
  induction t with
  | stop => exact (ne rfl).elim
  | ask q next ih =>
    by_cases h : a q = b q
    · simp only [eval, h] at ne
      obtain ⟨u, hu, hv, diff⟩ := ih (b q) ne
      exact ⟨u, by simp only [visits, h]; exact Or.inr hu, Or.inr hv, diff⟩
    · exact ⟨q, Or.inl rfl, Or.inl rfl, h⟩

theorem replay (t : Tree Q A D) (a b : Q → A)
    (same : ∀ q, visits a q t → a q = b q) :
    eval a t = eval b t ∧ ∀ u, visits a u t ↔ visits b u t := by
  induction t with
  | stop => exact ⟨rfl, fun _ => Iff.rfl⟩
  | ask q next ih =>
    have h := same q (Or.inl rfl)
    obtain ⟨eq, trace⟩ := ih (a q) (fun u hu => same u (Or.inr hu))
    simp only [eval, visits, ← h, eq, trace, iff_self, implies_true, and_self]

end Tree

-- On each singleton take its first differing list reply. The full table
-- also includes empty-run queries never issued during the full run.
theorem packing {I J W : Type} [Fintype I] [Fintype J] {p : ℕ}
    (empty full : J → Finset W) (slot : I → J) (single : I → Finset W)
    (keep : ∀ i, empty (slot i) ⊆ single i)
    (diff : ∀ i, empty (slot i) ≠ single i)
    (mark : J → W → Option I)
    (transfer : ∀ i w, w ∈ single i → w ∉ empty (slot i) →
      w ∈ full (slot i) ∧ mark (slot i) w = some i)
    (bound : ∀ j, (full j).card ≤ p) :
    Fintype.card I ≤ Fintype.card J * p := by
  classical
  have fresh (i : I) : ∃ w ∈ single i, w ∉ empty (slot i) := by
    by_contra! subset
    exact diff i (Finset.Subset.antisymm (keep i) subset)
  choose w hw hn using fresh
  let table := Σ j, ↥(full j)
  let charge : I → table := fun i => ⟨slot i, w i, (transfer i _ (hw i) (hn i)).1⟩
  let read : table → Option I := fun z => mark z.1 z.2
  have code (i : I) : read (charge i) = some i := (transfer i _ (hw i) (hn i)).2
  have inj : Function.Injective charge := by
    intro i j eq
    exact Option.some.inj ((code i).symm.trans ((congrArg read eq).trans (code j)))
  calc
    Fintype.card I ≤ Fintype.card table := Fintype.card_le_of_injective _ inj
    _ = ∑ j, (full j).card := by simp [table, Fintype.card_sigma]
    _ ≤ ∑ _j : J, p := Finset.sum_le_sum (fun j _ => bound j)
    _ = Fintype.card J * p := by simp

#print axioms escape
#print axioms Tree.divergence
#print axioms Tree.replay
#print axioms packing
end HiddenOrder
