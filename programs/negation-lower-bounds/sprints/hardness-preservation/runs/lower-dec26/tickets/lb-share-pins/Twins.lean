import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Pi
open Finset
open scoped Classical

/-! One literal per potential matching edge. No sharing of vertices between
copies is needed here. The final result counts negative certificates in a
general projection, independent of this construction. -/
namespace TwinPacking

variable {h : ℕ} {E : Type} (r c : E → Fin h) (live : E → Prop)

def Matching : Prop :=
  ∃ f : Fin h → E, (∀ i, r (f i) = i) ∧ Function.Injective (c ∘ f) ∧ ∀ i, live (f i)

def Adj (a b : E × Bool) : Prop :=
  (a.1 = b.1 ∧ a.2 ≠ b.2 ∧ live a.1) ∨ (r a.1 ≠ r b.1 ∧ c a.1 ≠ c b.1)

theorem clique (yes : Matching r c live) :
    ∃ g : Fin h × Bool → E × Bool, ∀ x y, x ≠ y → Adj r c live (g x) (g y) := by
  obtain ⟨f, row, col, on⟩ := yes
  refine ⟨fun x => (f x.1, x.2), ?_⟩
  rintro ⟨i, a⟩ ⟨j, b⟩ ne
  by_cases eq : i = j
  · subst j
    exact Or.inl ⟨rfl, fun e => ne (congrArg (Prod.mk i) e), on i⟩
  · exact Or.inr ⟨by simpa only [row] using eq, fun e => eq (col e)⟩

/-- In the absence of a perfect matching, color the active edges by fewer
than h endpoints using a deficient set of rows. -/
theorem cover (no : ¬Matching r c live) :
    ∃ k : {e // live e} → Fin (h-1), ∀ x y, k x = k y →
      r x.val = r y.val ∨ c x.val = c y.val := by
  let N (i : Fin h) := univ.filter fun j => ∃ e, r e = i ∧ c e = j ∧ live e
  have fail : ¬∀ S : Finset (Fin h), #S ≤ #(S.biUnion N) := by
    intro all
    obtain ⟨f, inj, good⟩ := (all_card_le_biUnion_card_iff_existsInjective' N).mp all
    have hw : ∀ i, ∃ e, r e = i ∧ c e = f i ∧ live e := fun i =>
      (mem_filter.mp (good i)).2
    choose g hg using hw
    refine no ⟨g, fun i => (hg i).1, ?_, fun i => (hg i).2.2⟩
    intro i j eq
    apply inj
    exact (hg i).2.1.symm.trans (eq.trans (hg j).2.1)
  push_neg at fail
  obtain ⟨S, small⟩ := fail
  let T := S.biUnion N
  have room : Fintype.card (↥(Sᶜ) ⊕ ↥T) ≤ Fintype.card (Fin (h-1)) := by
    rw [Fintype.card_sum, Fintype.card_coe, Fintype.card_coe, card_compl,
      Fintype.card_fin, Fintype.card_fin]
    change #T < #S at small
    have hs := card_le_univ S
    rw [Fintype.card_fin] at hs
    omega
  obtain ⟨code⟩ := Function.Embedding.nonempty_of_card_le room
  let pick (x : {e // live e}) : ↥(Sᶜ) ⊕ ↥T :=
    if hx : r x.val ∈ S then
      Sum.inr ⟨c x.val, mem_biUnion.mpr ⟨r x.val, hx,
        mem_filter.mpr ⟨mem_univ _, x.val, rfl, rfl, x.property⟩⟩⟩
    else Sum.inl ⟨r x.val, mem_compl.mpr hx⟩
  refine ⟨fun x => code (pick x), ?_⟩
  intro x y eq
  have same := code.injective eq
  unfold pick at same
  split at same <;> split at same
  · exact Or.inr (congrArg Subtype.val (Sum.inr.inj same))
  · contradiction
  · contradiction
  · exact Or.inl (congrArg Subtype.val (Sum.inl.inj same))

theorem colour (no : ¬Matching r c live) :
    ∃ f : E × Bool → Fin h ⊕ Fin (h-1), ∀ x y, Adj r c live x y → f x ≠ f y := by
  obtain ⟨k, hk⟩ := cover r c live no
  let f (x : E × Bool) : Fin h ⊕ Fin (h-1) :=
    if hx : x.2 = true ∧ live x.1 then Sum.inr (k ⟨x.1,hx.2⟩) else Sum.inl (r x.1)
  refine ⟨f, ?_⟩
  intro x y edge eq
  unfold f at eq
  split at eq <;> split at eq
  · rename_i ha hb
    rcases edge with ⟨_, diff, _⟩ | ⟨row,col⟩
    · exact diff (ha.1.trans hb.1.symm)
    · exact (hk _ _ (Sum.inr.inj eq)).elim row col
  · contradiction
  · contradiction
  · rename_i ha hb
    rcases edge with ⟨e, diff, on⟩ | ⟨row,_⟩
    · have a : x.2 ≠ true := fun h => ha ⟨h,on⟩
      have b : y.2 ≠ true := fun h => hb ⟨h,e ▸ on⟩
      exact diff ((Bool.eq_false_iff.mpr a).trans (Bool.eq_false_iff.mpr b).symm)
    · exact row (Sum.inl.inj eq)

/-- Any cover of a product of maximal losers by certificates that are
sound on the coordinatewise union of any pair they cover. -/
theorem capacity {I R X L : Type} [Fintype I] [Fintype R] [Fintype L]
    [SemilatticeSup X] (lose : X → Prop) (word : R → X) (inj : Function.Injective word)
    (maximal : ∀ r y, word r ≤ y → lose y → y = word r)
    (cert : L → (I → X) → Prop) (complete : ∀ f : I → R, ∃ l, cert l (word ∘ f))
    (sound : ∀ l x y, cert l x → cert l y → ∀ i, lose (x i ⊔ y i)) :
    Fintype.card R ^ Fintype.card I ≤ Fintype.card L := by
  choose code hc using complete
  have one : Function.Injective code := by
    intro f g eq
    have h := hc f
    rw [eq] at h
    funext i
    have z := sound _ _ _ h (hc g) i
    apply inj
    exact (maximal (f i) _ le_sup_left z).symm.trans (maximal (g i) _ le_sup_right z)
  simpa only [Fintype.card_fun] using Fintype.card_le_of_injective code one

#print axioms clique
#print axioms cover
#print axioms colour
#print axioms capacity
end TwinPacking
