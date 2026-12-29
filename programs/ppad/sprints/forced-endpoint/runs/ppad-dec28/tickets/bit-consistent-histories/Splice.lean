import Std

/- Each element of T is an entire table. A selector determines which
   table supplies the pair of outputs at each name. -/
namespace Splice

variable {V T : Type} [DecidableEq V]
variable (S P : T → V → V)

def balanced (x : V) (f : V → T) : Prop :=
  let y := S (f x) x
  let z := P (f x) x
  P (f y) y = x ↔ S (f z) z = x

def change (a b : T) (i j : V) : T := if j = i then b else a

/-- At a forbidden vertex any violation can already be made by changing
    one row of one of the original tables. Handles equal neighbours, loops
    and isolates. -/
theorem one_row (x : V) :
    (∀ f, balanced S P x f) ↔ (∀ (a b : T) (i : V), balanced S P x (change a b i)) := by
  refine ⟨fun h _ _ _ => h _, ?_⟩
  intro h f
  let y := S (f x) x
  let z := P (f x) x
  have hx (i : V) : change (f x) (f i) i x = f x := by
    by_cases eq : x = i
    · subst i; simp [change]
    · simp [change, eq]
  have altered (i : V) :
      P (change (f x) (f i) i y) y = x ↔ S (change (f x) (f i) i z) z = x := by
    have hi := h (f x) (f i) i
    dsimp only [balanced] at hi
    rw [hx] at hi
    exact hi
  change P (f y) y = x ↔ S (f z) z = x
  by_cases e : y = z
  · simpa only [e, change, if_true] using altered z
  · have hy : P (f y) y = x ↔ S (f x) z = x := by
      simpa [change, Ne.symm e] using altered y
    have hz : P (f x) y = x ↔ S (f z) z = x := by
      simpa [change, e] using altered z
    have ha : P (f x) y = x ↔ S (f x) z = x := by
      simpa [change] using altered x
    exact hy.trans (ha.symm.trans hz)

omit [DecidableEq V] in
/-- Independent evaluations at the two neighbours, even at equal names.
    Swapping one invocation suffices here too. -/
theorem fresh (x : V) :
    (∀ a b c, P b (S a x) = x ↔ S c (P a x) = x) ↔
    (∀ a b, (P b (S a x) = x ↔ S a (P a x) = x) ∧
             (P a (S a x) = x ↔ S b (P a x) = x)) := by
  refine ⟨fun h a b => ⟨h a b a, h a a b⟩, ?_⟩
  intro h a b c
  exact (h a b).1.trans ((h a a).1.symm.trans (h a c).2)

section
variable {A : Type} (left right : A → A → Prop)

/-- On the edge between phases zero and one, each opposite port has
    a fixed reciprocal edge. Balance therefore forces the other port
    to be reciprocal for every combination of independent rows. -/
theorem permutation
    (ltotal : ∀ x, ∃ y, left x y) (rtotal : ∀ y, ∃ x, right y x)
    (inL : ∀ x y z, left x y → right y z → z = x)
    (inR : ∀ x y z, right y x → left x z → z = y) :
    (∀ x, ∃ y, left x y ∧ ∀ z, left x z → z = y) ∧
    (∀ y, ∃ x, right y x ∧ ∀ z, right y z → z = x) ∧
    (∀ x y, left x y ↔ right y x) := by
  have edge : ∀ x y, left x y ↔ right y x := by
    intro x y
    constructor
    · intro e
      obtain ⟨z, hz⟩ := rtotal y
      rwa [inL _ _ _ e hz] at hz
    · intro e
      obtain ⟨z, hz⟩ := ltotal x
      rwa [inR _ _ _ e hz] at hz
  refine ⟨?_, ?_, edge⟩
  · intro x
    obtain ⟨y, hy⟩ := ltotal x
    exact ⟨y, hy, fun _ hz => inR _ _ _ ((edge x y).mp hy) hz⟩
  · intro y
    obtain ⟨x, hx⟩ := rtotal y
    exact ⟨x, hx, fun _ hz => inL _ _ _ ((edge x y).mpr hx) hz⟩
end

#print axioms one_row
#print axioms fresh
#print axioms permutation

end Splice
