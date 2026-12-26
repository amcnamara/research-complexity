import Mathlib.Data.Nat.Choose.Bounds
import Counting
import Loss

/- The graph identities are supplied on a subfamily of the required
   labelled pairs. Histories live in an arbitrary preorder for each site.
   No order is assumed on the traces of two inputs at other sites. -/
namespace LossCounting
open Finset
variable {E J : Type}

def trim (D : ℕ) (L : Finset E) : Finset E :=
  if L.card ≤ D then L else ∅

lemma trim_size (D : ℕ) (L : Finset E) : (trim D L).card ≤ D := by
  unfold trim
  split
  · assumption
  · simp

variable [DecidableEq E]

/-- Apply the pinned frozen-history and cover inequalities to the
    two-sided count. In the graph instance U is the active bridge
    universe, g = d+1 and r = ceil((d+1-b-c)/2). -/
theorem site_bound (U : Finset E) (a d b c : ℕ) (sites : Finset J)
    (x y : Finset E → Finset E)
    (Hist : J → Type) [∀ j, Preorder (Hist j)]
    (trace : ∀ j, Finset E → Hist j)
    (P : ∀ j, Finset E → Hist j → Finset E)
    (size : U.card = 2*a + (d+1))
    (hb : 1 ≤ b) (small : b+c < d+1)
    (shape : ∀ S ∈ U.powersetCard a, ∀ H ∈ (U \ S).powersetCard a,
      (y H).card = (x S).card + d ∧
      y H \ x S = (U \ S) \ H ∧
      ∃ f ∈ x S, x S ∩ y H = (x S).erase f)
    (mono : ∀ j ∈ sites, ∀ z w i k, z ⊆ w → i ≤ k → P j z i ⊆ P j w k)
    (loss : ∀ j ∈ sites, ∀ z i, ∀ e ∈ z, (P j z i \ P j (z.erase e) i).card ≤ b)
    (success : ∀ S ∈ U.powersetCard a, ∀ H ∈ (U \ S).powersetCard a, ∃ j ∈ sites,
      trace j (x S) ≤ trace j (y H) ∧
      x S ⊆ P j (x S) (trace j (x S)) ∧ P j (y H) (trace j (y H)) ⊆ y H ∧
      (P j (y H) (trace j (y H))).card ≤ (P j (x S) (trace j (x S))).card + c) :
    let r := (d+2-b-c)/2
    (a+(d+1))^r ≤ 2 * sites.card * (d+b).choose r * (d+1)^r := by
  let L (j : J) (S : Finset E) := trim (d+b) (P j (x S) (trace j (x S)) \ x S)
  let R (j : J) (H : Finset E) := trim (d+b) (y H \ P j (y H) (trace j (y H)))
  refine bound U a (d+1) ((d+2-b-c)/2) (d+b) sites L R size (by omega)
    (fun _ _ _ => trim_size _ _) (fun _ _ _ => trim_size _ _) ?_
  intro S hs H hh
  obtain ⟨diff, back, f, hf, erase⟩ := shape S hs H hh
  obtain ⟨j, hj, earlier, yes, no, window⟩ := success S hs H hh
  have cost := OrbitLoss.frozen (P j) (x S) (y H) _ _ b (mono j hj) earlier
    (by rw [erase]; exact loss j hj _ _ _ hf)
  have near : (y H \ x S).card = d + 1 := by
    obtain ⟨subS, cardS⟩ := mem_powersetCard.mp hs
    obtain ⟨subH, cardH⟩ := mem_powersetCard.mp hh
    rw [back, card_sdiff subH, card_sdiff subS, cardS, cardH, size]
    omega
  obtain ⟨ls, rs, both⟩ := OrbitLoss.cover (x S) (y H) _ _ d b c yes no diff near cost window
  refine ⟨j, hj, ?_⟩
  unfold L R trim
  rw [if_pos ls, if_pos rs, ← back]
  omega

/-- A shared edge set C, the cycle-closing edge f, and the active
    bridges U give precisely the identities required by site_bound. -/
theorem bridge_shape (U C : Finset E) (f : E) (a d : ℕ)
    (size : U.card = 2*a + (d+1)) (free : Disjoint C U)
    (fc : f ∉ C) (fu : f ∉ U)
    (S : Finset E) (hs : S ∈ U.powersetCard a)
    (H : Finset E) (hh : H ∈ (U \ S).powersetCard a) :
    let x := insert f (C ∪ S)
    let y := C ∪ (U \ H)
    y.card = x.card + d ∧ y \ x = (U \ S) \ H ∧
      ∃ e ∈ x, x ∩ y = x.erase e := by
  obtain ⟨ss, cs⟩ := mem_powersetCard.mp hs
  obtain ⟨sh, ch⟩ := mem_powersetCard.mp hh
  have hu : H ⊆ U := Subset.trans sh sdiff_subset
  have fs : f ∉ S := fun h => fu (ss h)
  have sy : S ⊆ U \ H := fun i hi =>
    mem_sdiff.mpr ⟨ss hi, fun hn => (mem_sdiff.mp (sh hn)).2 hi⟩
  have cx : Disjoint C S := Disjoint.mono_right ss free
  have cy : Disjoint C (U \ H) := Disjoint.mono_right sdiff_subset free
  have fx : f ∉ C ∪ S := by simp [fc, fs]
  dsimp only
  refine ⟨?_, ?_, f, mem_insert_self _ _, ?_⟩
  · rw [card_union_of_disjoint cy, card_sdiff hu, card_insert_of_not_mem fx,
        card_union_of_disjoint cx, ch, cs, size]
    omega
  · ext i
    simp only [mem_sdiff, mem_union, mem_insert]
    constructor
    · rintro ⟨(hi|⟨hi,hni⟩),hout⟩
      · exact (hout (.inr (.inl hi))).elim
      exact ⟨⟨hi, fun h => hout (.inr (.inr h))⟩, hni⟩
    · rintro ⟨⟨hi,hs'⟩,hn⟩
      refine ⟨.inr ⟨hi, hn⟩, ?_⟩
      rintro (rfl|hc|ht)
      · exact fu hi
      · exact disjoint_left.mp free hc hi
      · exact hs' ht
  · rw [erase_insert fx]
    ext i
    simp only [mem_inter, mem_insert, mem_union]
    constructor
    · rintro ⟨h | h, hy⟩
      · subst i
        rcases hy with hc|hu'
        · exact (fc hc).elim
        · exact (fu (mem_sdiff.mp hu').1).elim
      exact h
    · intro h
      exact ⟨.inr h, Or.imp_right (@sy i) h⟩

/-- Uniform scaling, before taking logs. In the graph application
    g = d+1, D = d+b and g ≤ 2 log₂ n. -/
theorem uniform (m a g D q r : ℕ) (slots : m ≤ 2*a + g + 1) (pos : 1 ≤ g)
    (cost : D ≤ 2*g)
    (h : (a+g)^r ≤ 2*q * D.choose r * g^r) :
    (7*m)^r ≤ 2*q * (28*g^2)^r := by
  have size : 7*m ≤ 14*(a+g) := by omega
  have boundD := (Nat.choose_le_pow D r).trans (Nat.pow_le_pow_left cost r)
  calc
    _ ≤ (14*(a+g))^r := Nat.pow_le_pow_left size r
    _ = 14^r * (a+g)^r := mul_pow _ _ _
    _ ≤ 14^r * (2*q * D.choose r * g^r) := Nat.mul_le_mul_left _ h
    _ ≤ 14^r * (2*q * (2*g)^r * g^r) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ boundD))
    _ = _ := by rw [show 28*g^2 = 14*(2*g)*g by ring, mul_pow (14*(2*g)), mul_pow 14]; ring

#print axioms bridge_shape
#print axioms uniform
#print axioms site_bound
end LossCounting
