import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum

namespace VisibleSums

/- A selected derivation at one refining price. S is the type of *physical*
   sum gates. All occurrences with the same name use the same two sets.
   The predicate covered allows even inconsistent choices at repeated gates,
   so the descent applies in particular to coherent choices. -/

inductive Trace (G S : Type) where
  | leaf (a : G)
  | pass (child : Trace G S)
  | plus (name : S) (left right : Trace G S)

variable {G S : Type} [AddCommMonoid G]
namespace Trace

def value : Trace G S → G
  | leaf a => a
  | pass t => t.value
  | plus _ l r => l.value + r.value

def covered (L H : Set G) (A B : S → Set G) : Trace G S → G → Prop
  | leaf a, _ => a ∈ L
  | pass t, c => covered L H A B t c
  | plus g l r, c =>
      (l.value ∈ A g ∨ r.value + c ∈ H) ∧
      (r.value ∈ B g ∨ l.value + c ∈ H) ∧
      covered L H A B l (r.value + c) ∧ covered L H A B r (l.value + c)

def inside (L : Set G) (A B : S → Set G) : Set G :=
  {v | v ∈ L ∨ ∃ g a b, a ∈ A g ∧ b ∈ B g ∧ v = a + b}

theorem cut (L H : Set G) (A B : S → Set G) (t : Trace G S)
    (c : G) (hc : c ∈ H) (ht : covered L H A B t c) :
    ∃ v ∈ inside L A B, ∃ d ∈ H, t.value + c = v + d := by
  induction t generalizing c with
  | leaf a => exact ⟨a, Or.inl ht, c, hc, rfl⟩
  | pass t ih => exact ih c hc ht
  | plus g l r il ir =>
    obtain ⟨hl, hr, tl, tr⟩ := ht
    by_cases left : r.value + c ∈ H
    · obtain ⟨v, hv, d, hd, eq⟩ := il _ left tl
      exact ⟨v, hv, d, hd, by rw [value, add_assoc, eq]⟩
    by_cases right : l.value + c ∈ H
    · obtain ⟨v, hv, d, hd, eq⟩ := ir _ right tr
      exact ⟨v, hv, d, hd, by rw [value, add_comm l.value, add_assoc, eq]⟩
    exact ⟨l.value + r.value,
      Or.inr ⟨g, _, _, hl.resolve_right left, hr.resolve_right right, rfl⟩, c, hc, rfl⟩

end Trace

/- A count with repeated inside and outside labels. Two orientations of
   each nonrepresentative use off-diagonal ordered pairs. The diagonal
   positions are reserved explicitly, to retain the binomial coefficient. -/

variable {W T B : Type}

def orient (b : Bool) (x y : B) : B × B := if b then (y, x) else (x, y)

theorem count [Fintype W] [Fintype T] [Fintype B]
    (p : W → G) (twice : ∀ g : G, g + g = 0)
    (inj : Function.Injective p)
    (pair : ∀ x y z w, x ≠ y → p x + p y = p z + p w → x = z ∨ x = w)
    (u : T → G) (v : B → G) (rep : ∀ x, ∃ t b, p x = u t + v b) :
    Fintype.card W * 2 + Fintype.card B ≤
    Fintype.card T * 2 + Fintype.card B * Fintype.card B := by
  classical
  choose t b ht using rep
  let a (x : W) : W := Classical.choose (show ∃ y, t y = t x from ⟨x, rfl⟩)
  have ta (x : W) : t (a x) = t x :=
    Classical.choose_spec (show ∃ y, t y = t x from ⟨x, rfl⟩)
  have eqA {x y : W} (h : t x = t y) : a x = a y := by
    unfold a
    congr 1
    simp only [h]
  have sep (x : W) (h : a x ≠ x) : b x ≠ b (a x) := by
    intro same
    apply h
    apply inj
    rw [ht (a x), ht x, ta, same]
  have diff (x : W) (k : Bool) :
      p x + p (a x) =
        v (orient k (b x) (b (a x))).1 + v (orient k (b x) (b (a x))).2 := by
    rw [ht x, ht (a x), ta, add_add_add_comm, twice, zero_add]
    cases k
    · rfl
    · exact add_comm _ _
  let code : (W × Bool) ⊕ B → (T × Bool) ⊕ (B × B)
    | .inr j => .inr (j,j)
    | .inl (x,k) =>
      if a x = x then .inl (t x,k) else .inr (orient k (b x) (b (a x)))
  have nodiag (x : W) (k : Bool) (j : B) : code (.inl (x,k)) ≠ code (.inr j) := by
    dsimp [code]
    split
    · simp
    · rename_i h
      have hne := sep x h
      intro he
      have hp := Sum.inr.inj he
      cases k
      · exact hne ((congrArg Prod.fst hp).trans (congrArg Prod.snd hp).symm)
      · exact hne ((congrArg Prod.snd hp).trans (congrArg Prod.fst hp).symm)
  have ci : Function.Injective code := by
    rintro (⟨x,k⟩ | i) (⟨y,l⟩ | j) h
    · dsimp [code] at h
      by_cases hx : a x = x
      · by_cases hy : a y = y
        · simp [hx, hy] at h
          have same := eqA h.1
          rw [hx, hy] at same
          rw [same, h.2]
        · simp [hx, hy] at h
      by_cases hy : a y = y
      · simp [hx, hy] at h
      simp only [if_neg hx, if_neg hy, Sum.inr.injEq] at h
      have he : p x + p (a x) = p y + p (a y) := by rw [diff x k, diff y l, h]
      have hxy : x = y := by
        rcases pair x (a x) y (a y) (Ne.symm hx) he with hxy | hyx
        · exact hxy
        · exfalso
          exact hx ((eqA (show t x = t y by rw [hyx, ta])).trans hyx.symm)
      subst y
      have hn := sep x hx
      cases k <;> cases l
      · rfl
      · exact False.elim (hn (congrArg Prod.fst h))
      · exact False.elim (hn (congrArg Prod.snd h))
      · rfl
    · exact False.elim (nodiag x k j h)
    · exact False.elim (nodiag y l i h.symm)
    · simpa [code] using h
  simpa only [Fintype.card_sum, Fintype.card_prod, Fintype.card_bool] using
    Fintype.card_le_of_injective code ci

#print axioms Trace.cut
#print axioms count
end VisibleSums
