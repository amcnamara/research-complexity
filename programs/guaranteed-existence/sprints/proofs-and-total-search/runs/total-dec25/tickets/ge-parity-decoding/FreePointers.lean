import Nearby

/-! Apply the local answer restriction to the fictitious observations
of ZeroProbes. The decoder runs only on real inputs. -/

namespace Nearby
open Residual Pointers ZeroProbes Agreement Decoding Finset
open scoped Classical
noncomputable section
variable {V : Type} {t r : ℕ} {R T K : Log V t}
variable {tag : V → Tag t} {s p : Pointer V t} {a : Answer V t}

/-- Check the reciprocal choice at the named label, or zero for null. -/
def check (s : Pointer V t) (v : V) (o : Option V) (x : Input t) : ℤ :=
  if o.isSome ∧ s (o.getD v) x = some v then 1 else 0

theorem check_stable (hs : Budget tag 0 s R) (v : V) (o : Option V) (x y : Input t)
    (h : readAt x (tag (o.getD v)) = readAt y (tag (o.getD v))) :
    check s v o x = check s v o y := by
  rw [check,check,at_zero s tag hs _ _ _ h]

variable [Fintype V]

theorem checks (s p : Pointer V t) (x : Input t) (v : V) :
    flow s p x v = check s v (p v x) x - check p v (s v x) x := by
  simp only [flow,Fintype.sum_bool,incidence,if_true,Bool.false_eq_true,if_false,
    ← sub_eq_add_neg,sum_sub_distrib,edge]
  have h (a b : Pointer V t) :
      (∑ u, if a u x = some v ∧ b v x = some u then (1 : ℤ) else 0) =
        check a v (b v x) x := by
    cases e : b v x with
    | none => simp [check]
    | some u =>
      rw [sum_eq_single u]
      · simp [check]
      · intro l _ e; simp [Ne.symm e]
      · simp
  rw [h]
  have swap (u : V) : (s v x = some u ∧ p u x = some v) ↔
      (p u x = some v ∧ s v x = some u) := and_comm
  simp_rw [swap]
  rw [h]

variable (hs : Budget tag 0 s R) (hp : Budget tag 0 p T)
    (ha : Decoder tag r a K) (root : V)
    (correct : ∀ x v, v ≠ root → flow s p x v ≠ 0 → Valid x (a v x))
include hs hp ha correct

theorem at_endpoint (big : r+2 < t) (x : Input t) (v : V)
    (ne : v ≠ root) (nz : flow s p x v ≠ 0) :
    a v x ∈ ({tag v,tag ((p v x).getD v),tag ((s v x).getD v)} : Finset (Tag t)) := by
  have size := (ha v x).1
  refine nearby (x := x) _ _ (check_stable hs v (p v x)) (check_stable hp v (s v x))
    (S := K v x) (by omega) ?_ ?_
  · intro y hfix bad
    by_contra e
    have hy : flow s p y v ≠ 0 := by
      rw [checks,at_zero p tag hp v x y hfix.1,at_zero s tag hs v x y hfix.1]
      exact sub_ne_zero.mpr e
    have ok := correct y v ne hy
    rw [((ha v x).2 y hfix.1 hfix.2).2] at ok
    exact bad ok
  · rw [checks] at nz
    exact sub_ne_zero.mp nz

omit ha correct in
theorem realize_checks (i j : Fin t) (ij : i ≠ j) (v : V) :
    ∃ x, flow (simulated s tag i j) (simulated p tag i j) 0 v = flow s p x v ∧
      ∀ z ∈ ({tag v,tag ((p v x).getD v),tag ((s v x).getD v)} : Finset (Tag t)),
        ¬ Valid x z := by
  let fv := fun u => fictitious i j (tag u)
  let u := (p v (fv v)).getD v
  let l := (s v (fv v)).getD v
  obtain ⟨x,h⟩ := realize i j ij (tag v) (tag u) (tag l)
  have hw : readAt x (tag v) = readAt (fv v) (tag v) := h _ (by simp)
  have pv := at_zero p tag hp v _ _ hw
  have sv := at_zero s tag hs v _ _ hw
  refine ⟨x,?_,?_⟩
  · have hu := at_zero s tag hs u x (fv u) (h _ (by simp))
    have hl := at_zero p tag hp l x (fv l) (h _ (by simp))
    rw [checks,checks,← pv,← sv]
    change (if (p v (fv v)).isSome ∧ s u (fv u) = some v then (1:ℤ) else 0) -
      (if (s v (fv v)).isSome ∧ p l (fv l) = some v then (1:ℤ) else 0) = _
    rw [hu,hl]
    rfl
  · rw [← pv,← sv]
    intro z hz
    unfold Valid
    rw [h z hz]
    exact invalid i j ij z

theorem decoder_bound (source : ∀ x, flow s p x root = -1) : t ≤ r+2 := by
  by_contra! big
  let i : Fin t := ⟨0,by omega⟩
  let j : Fin t := ⟨1,by omega⟩
  have ij : i ≠ j := by simp [i,j]
  let ss := simulated s tag i j
  let pp := simulated p tag i j
  have atRoot : flow ss pp 0 root = -1 := by
    obtain ⟨x,e,_⟩ := realize_checks hs hp i j ij root
    exact e.trans (source x)
  have balanced (v : V) (ne : v ≠ root) : flow ss pp 0 v = 0 := by
    obtain ⟨x,e,invalidTags⟩ := realize_checks hs hp i j ij v
    rw [e]
    by_contra nz
    exact invalidTags _ (at_endpoint hs hp ha root correct big x v ne nz) (correct x v ne nz)
  have total := balance_answers ss pp a root 0 atRoot
  have hz : ∑ v ∈ univ.erase root, ∑ d, part ss pp a v d 0 = 0 := by
    apply sum_eq_zero
    intro v hv
    simp [part,balanced v (mem_erase.mp hv).1]
  omega

#print axioms Nearby.at_endpoint
#print axioms Nearby.decoder_bound
end
end Nearby
