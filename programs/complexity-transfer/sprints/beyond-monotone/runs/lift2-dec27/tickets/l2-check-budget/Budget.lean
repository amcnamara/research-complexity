import Mathlib.Data.Finset.Card
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace BudgetCheck

/-- Eliminate one shared inversion from an OR on disjoint blocks. The
    continuation only needs to be monotone in the one cut wire. -/
theorem orCut {X : Type} (bot : X) (f : X → Bool) (g : X → X → Bool)
    (F : X → X → Bool → Bool) (zero : f bot = false)
    (first : ∀ a y, g a bot = true → g a y = true)
    (last : ∀ a, F a bot false = true → F a bot true = true)
    (spec : ∀ x y, F x y (!(g x y)) = (f x || f y)) :
    (∃ a, ∀ y, F a y false = f y) ∨ (∀ x, F x bot true = f x) := by
  classical
  by_cases h : ∃ a, f a = false ∧ g a bot = true
  · obtain ⟨a, ha, hb⟩ := h
    left
    refine ⟨a, fun y => ?_⟩
    have on : g a y = true := first a y hb
    simpa [on, ha] using spec a y
  · right
    intro x
    cases e : g x bot with
    | false => simpa [zero, e] using spec x bot
    | true =>
      have hx : f x = true := by
        cases k : f x
        · exact (h ⟨x,k,e⟩).elim
        · rfl
      have hf : F x bot false = true := by simpa [e, hx] using spec x bot
      rw [hx]
      exact last x hf

section Glue
variable {V E C : Type} (left right : E → V)

/-- Local choices obtained from different pins can be glued if every
    cross-component edge had at most one possible value before pinning.
    A tuple is represented by arbitrary values off its own star. -/
theorem glue (part : V → C) (allowed : V → (E → Bool) → Prop)
    (fixed : ∀ e, part (left e) ≠ part (right e) →
       ∀ x y, allowed (left e) x → allowed (right e) y → x e = y e)
    (localRows : ∀ i, ∃ a : V → E → Bool,
       (∀ v, part v = i → allowed v (a v)) ∧
       (∀ e, part (left e) = i → part (right e) = i →
          a (left e) e = a (right e) e)) :
    ∃ z : E → Bool, ∀ v, ∃ x, allowed v x ∧
      ∀ e, left e = v ∨ right e = v → z e = x e := by
  classical
  choose a ha using localRows
  let pick := fun v => a (part v) v
  have valid : ∀ v, allowed v (pick v) := fun v => (ha (part v)).1 v rfl
  have agree : ∀ e, pick (left e) e = pick (right e) e := by
    intro e
    by_cases h : part (left e) = part (right e)
    · unfold pick
      rw [h]
      exact (ha _).2 e h rfl
    · exact fixed e h _ _ (valid _) (valid _)
  refine ⟨fun e => pick (left e) e, fun v => ⟨pick v, valid v, ?_⟩⟩
  intro e he
  change pick (left e) e = pick v e
  rcases he with h | h
  · rw [h]
  · rw [agree, h]

/-- Along an order in a rooted forest, an added vertex needs at most
    one earlier match. Other edges have already been fixed. -/
theorem forest {A : Type} (ok : ℕ → A → Prop) (pair : ℕ → A → ℕ → A → Prop)
    (n : ℕ) (parent : ℕ → ℕ)
    (nonempty : ∀ i < n, ∃ a, ok i a)
    (support : ∀ i < n, parent i < i → ∀ b, ok (parent i) b →
      ∃ a, ok i a ∧ pair (parent i) b i a)
    (others : ∀ i < n, ∀ j < i, j ≠ parent i → ∀ a b,
      ok j b → ok i a → pair j b i a) :
    ∃ z : ℕ → Option A, ∀ i < n, ∃ a, z i = some a ∧ ok i a ∧
      ∀ j < i, ∀ b, z j = some b → pair j b i a := by
  classical
  induction n with
  | zero => exact ⟨fun _ => none, by simp⟩
  | succ n ih =>
    obtain ⟨z,hz⟩ := ih (fun i hi => nonempty i (by omega))
      (fun i hi => support i (by omega)) (fun i hi => others i (by omega))
    have next : ∃ a, ok n a ∧ ∀ b, parent n < n → z (parent n) = some b →
        pair (parent n) b n a := by
      by_cases h : parent n < n
      · obtain ⟨b,hb,valid,_⟩ := hz _ h
        obtain ⟨a,ha,pa⟩ := support n (by omega) h b valid
        refine ⟨a, ha, fun b' _ e => ?_⟩
        have eq := Option.some.inj (e.symm.trans hb)
        exact eq.symm ▸ pa
      · obtain ⟨a,ha⟩ := nonempty n (by omega)
        exact ⟨a,ha,fun _ h' => (h h').elim⟩
    obtain ⟨a,ha,pa⟩ := next
    refine ⟨fun i => if i = n then some a else z i, ?_⟩
    intro i hi
    rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hi) with eq | lt
    · subst i
      refine ⟨a, if_pos rfl, ha, ?_⟩
      intro j hj b e
      simp only [if_neg (ne_of_lt hj)] at e
      by_cases h : j = parent n
      · subst j
        exact pa b hj e
      · obtain ⟨c,hc,hvalid,_⟩ := hz j hj
        rw [e] at hc
        exact others n (by omega) j hj h a b (Option.some.inj hc ▸ hvalid) ha
    · obtain ⟨b,e,hb,hp⟩ := hz i lt
      refine ⟨b, (if_neg (ne_of_lt lt)).trans e, hb, ?_⟩
      intro j hj c ec
      simp only [if_neg (show j ≠ n by omega)] at ec
      exact hp j hj c ec
end Glue

#print axioms orCut
#print axioms forest
#print axioms glue
end BudgetCheck
