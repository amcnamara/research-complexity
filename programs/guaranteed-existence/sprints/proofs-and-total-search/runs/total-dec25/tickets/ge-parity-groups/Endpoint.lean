import Causal
import Decode

/-! Fix the actual imbalance before considering any decoder. The cell
of observations is allowed to include both named neighbors, even when
one of the reciprocal checks fails. -/

namespace GroupsBound
open Residual Pointers Extra Agreement Decoding Finset
open scoped Classical
noncomputable section
variable {V : Type} {t n : ℕ}

abbrev View (t : ℕ) := Fin t → Q
abbrev Key (t : ℕ) := View t × View t × View t

def LocalPointer (tag : V → Tag t) (p : Pointer V t) :=
  ∀ v x y, readAt x (tag v) = readAt y (tag v) → p v x = p v y

variable (tag : V → Tag t) (s p : Pointer V t) (v : V) (x : Input t)

def named := [tag ((p v x).getD v),tag ((s v x).getD v)]

def key : Key t :=
  (readAt x (tag v), readAt x (tag ((p v x).getD v)), readAt x (tag ((s v x).getD v)))

variable {tag s p} (hs : LocalPointer tag s) (hp : LocalPointer tag p)
include hs hp

theorem key_eq (y : Input t) :
    key tag s p v x = key tag s p v y ↔ Same (tag v) (named tag s p v x) x y := by
  by_cases h : readAt x (tag v) = readAt y (tag v)
  · simp [key,Same,named,h,hs v x y h,hp v x y h]
  simp [key,Same,h]

variable [Fintype V]

theorem stable_flow (y : Input t) (h : Same (tag v) (named tag s p v x) x y) :
    flow s p x v = flow s p y v := by
  have a := hs v x y h.1
  have b := hp v x y h.1
  apply sum_congr rfl
  intro u _
  apply sum_congr rfl
  intro bit _
  cases bit
  · by_cases he : s v x = some u
    · have eq := hp u x y (h.2 (tag u) (by simp [named,he]))
      simp [incidence,edge,a,eq]
    simp [incidence,edge,← a,he]
  · by_cases he : p v x = some u
    · have eq := hs u x y (h.2 (tag u) (by simp [named,he]))
      simp [incidence,edge,b,eq]
    simp [incidence,edge,← b,he]

def contribution (tag : V → Tag t) (s p : Pointer V t) (v : V) (c : Key t) (y : Input t) : ℤ :=
  if key tag s p v y = c then flow s p y v else 0

theorem reads_cell :
    Sees (tag v) (named tag s p v x) ∅ (contribution tag s p v (key tag s p v x)) := by
  intro y z hy hz _
  have test (a : Input t) :
      contribution tag s p v (key tag s p v x) a =
      if Same (tag v) (named tag s p v x) x a then flow s p x v else 0 := by
    by_cases h : Same (tag v) (named tag s p v x) x a
    · have e := (key_eq v x hs hp a).mpr h
      rw [contribution,if_pos e.symm,if_pos h,stable_flow v x hs hp a h]
    have ne : key tag s p v a ≠ key tag s p v x :=
      fun e => h ((key_eq v x hs hp a).mp e.symm)
    rw [contribution,if_neg ne,if_neg h]
  rw [test,test]
  have eq : Same (tag v) (named tag s p v x) x y ↔ Same (tag v) (named tag s p v x) x z :=
    ⟨fun h => h.trans ⟨hy,hz⟩,fun h => h.trans ⟨hy.symm,fun u hu => (hz u hu).symm⟩⟩
  simp only [eq]

theorem cell_zero {G : List (Group t)} (split : SplitRows 3 G) (len : G.length = 4)
    (has : ∀ y, flow s p y v ≠ 0 → ¬ EmptyHull (tag v) (named tag s p v y) y)
    (c : Key t) : ∑ y, weight H G univ 1 y * contribution tag s p v c y = 0 := by
  by_cases ex : ∃ x, key tag s p v x = c ∧ flow s p x v ≠ 0
  · obtain ⟨x,rfl,nz⟩ := ex
    have yes := has x nz
    unfold EmptyHull at yes
    push_neg at yes
    obtain ⟨d,hd,hv⟩ := yes
    obtain ⟨C,hw,sz,move⟩ := translate (s := 3) (reads_cell v x hs hp) (by simp [named])
    refine transfer (w := tag v) (d := d) (I := Unit) split
      (fun _ => contribution tag s p v (key tag s p v x)) _ ?_ ?_ ?_
    · intro _
      exact ⟨C,hw,by simpa [len,named] using sz,move⟩
    · intro y; simp
    · intro y h
      have e : key tag s p v y = key tag s p v x := by
        by_contra ne
        simp [contribution,ne] at h
      have fixed := ((key_eq v x hs hp y).mp e.symm).hull_eq hd
      unfold Valid
      rw [← fixed]
      exact hv
  apply sum_eq_zero
  intro y _
  by_cases he : key tag s p v y = c
  · have hz : flow s p y v = 0 := Classical.byContradiction fun hn => ex ⟨y,he,hn⟩
    simp [contribution,hz]
  simp [contribution,he]

variable (root : V) (source : ∀ x, flow s p x root = -1)
include source

/-- Existence of a cell without a valid span member is independent of the decoder. -/
theorem hard_cell (size : 16 ≤ t) :
    ∃ v, v ≠ root ∧ ∃ x, flow s p x v ≠ 0 ∧ EmptyHull (tag v) (named tag s p v x) x := by
  by_contra no
  obtain ⟨G,len,split,_⟩ := allocate 3 4 (univ : Group t) (by simpa using size)
  have zero : ∑ y, ∑ v ∈ univ.erase root, ∑ c,
      weight H G univ 1 y * contribution tag s p v c y = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro v hv
    have ne := (mem_erase.mp hv).1
    rw [sum_comm]
    apply sum_eq_zero
    intro c _
    exact cell_zero v hs hp split len (fun x nz h => no ⟨v,ne,x,nz,h⟩) c
  have balance (y : Input t) : ∑ v ∈ univ.erase root, ∑ c, contribution tag s p v c y = 1 := by
    have h := balance_answers s p (fun v _ => tag v) root y (source y)
    simpa [contribution,part,← sum_mul] using h
  simp_rw [← mul_sum,balance,mul_one] at zero
  exact nonzero_mass split univ 1 (by decide) zero

/-- Even if the whole triple of residuals can be used to select the tree,
the depth still has to satisfy the counting bound. -/
theorem informed (size : 16 ≤ t)
    (choose : V → Key t → Tree t n)
    (correct : ∀ v x, v ≠ root → flow s p x v ≠ 0 →
      Valid x (run (choose v (key tag s p v x)) x)) :
    4^(t-n-2) ≤ 2^(n+1) * 3^(t-n-2) := by
  obtain ⟨v,ne,x,nz,empty⟩ := hard_cell hs hp root source size
  apply tree_bound (choose v (key tag s p v x)) (by simp [named]) empty
  intro y h
  rw [(key_eq v x hs hp y).mpr h]
  exact correct v y ne (by rw [← stable_flow v x hs hp y h]; exact nz)

/-- The actual interface supplies only the own tag to the decoder. -/
theorem lower_bound (size : 16 ≤ t) (choose : V → View t → Tree t n)
    (correct : ∀ v x, v ≠ root → flow s p x v ≠ 0 →
      Valid x (run (choose v (readAt x (tag v))) x)) :
    4^(t-n-2) ≤ 2^(n+1) * 3^(t-n-2) ∧ 2*t ≤ 7*n+8 := by
  have bound := informed hs hp root source size (fun v a => choose v a.1) correct
  exact ⟨bound,linear bound⟩

#print axioms GroupsBound.hard_cell
#print axioms GroupsBound.informed
#print axioms GroupsBound.lower_bound
end
end GroupsBound
