import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-! An arbitrary common contribution to the two Bob slots cancels between
rows. This local statement uses only the affine differences of the defects. -/
namespace CommonOffset
abbrev Bit := ZMod 2
variable {Y X : Type} [AddCommGroup Y]

def affine (p : Y → Bit) : Prop := ∀ a b c, p (a - b + c) = p a - p b + p c

theorem bit : ∀ x : Bit, x = 0 ∨ x = 1 := by decide

theorem planes (P Q h : Y → Bit) (hp : affine P) (hq : affine Q) (hh : affine h)
    (onto : ∀ a b, ∃ y, P y = a ∧ Q y = b)
    (hz : ∀ y, P y = 0 → Q y = 0 → h y = 0) :
    ∃ s t, ∀ y, h y = s * P y + t * Q y := by
  obtain ⟨o, po, qo⟩ := onto 0 0
  obtain ⟨a, pa, qa⟩ := onto 1 0
  obtain ⟨b, pb, qb⟩ := onto 0 1
  have ho := hz o po qo
  have same (u v : Y) (p : P u = P v) (q : Q u = Q v) : h u = h v := by
    have hu := hz (u - v + o) (by rw [hp, p, po, sub_self, add_zero])
      (by rw [hq, q, qo, sub_self, add_zero])
    rw [hh, ho, add_zero] at hu
    exact sub_eq_zero.mp hu
  refine ⟨h a, h b, fun y => ?_⟩
  rcases bit (P y) with py|py <;> rcases bit (Q y) with qy|qy
  · simp [py, qy, hz y py qy]
  · simp [py, qy, same y b (py.trans pb.symm) (qy.trans qb.symm)]
  · simp [py, qy, same y a (py.trans pa.symm) (qy.trans qa.symm)]
  · have eq := same y (a - o + b) (by simp [hp a o b, py, pa, po, pb])
        (by simp [hq a o b, qy, qa, qo, qb])
    simp [eq, hh a o b, ho, py, qy]

/-- Equal decoded stars may repeat on many global rows. At a fixed host
vertex a *single* contribution independent of the row absorbs all nonlinearity. -/
theorem normalize (P D : X → Y → Bit) (lin : ∀ i, affine (P i))
    (diff : ∀ i j, affine (fun y => D i y - D j y))
    (valid : ∀ i y, P i y = 0 → D i y = 0)
    (other : ∀ i, ∃ j, P i ≠ P j)
    (pair : ∀ i j, P i ≠ P j → ∀ a b, ∃ y, P i y = a ∧ P j y = b)
    (apart : ∀ i j k, P i ≠ P j → P i ≠ P k →
      ∃ y, P i y = 1 ∧ P j y = 0 ∧ P k y = 0) :
    ∃ s : X → Bit, ∀ i j y, D i y - s i * P i y = D j y - s j * P j y := by
  have rep (i j : X) (ne : P i ≠ P j) :
      ∃ a b, ∀ y, D i y - D j y = a * P i y + b * P j y :=
    planes (P i) (P j) _ (lin i) (lin j) (diff i j) (pair i j ne)
      (fun y p q => by simp [valid i y p, valid j y q])
  have first (i : X) : ∃ s : Bit, ∀ j, P i ≠ P j →
      ∃ t, ∀ y, D i y - D j y = s * P i y + t * P j y := by
    obtain ⟨k, nk⟩ := other i
    obtain ⟨s, _, h⟩ := rep i k nk
    refine ⟨s, fun j nj => ?_⟩
    obtain ⟨u, t, g⟩ := rep i j nj
    obtain ⟨y, py, qy, ry⟩ := apart i j k nj nk
    have hv := h y
    have gv := g y
    simp [py, qy, ry, valid k y ry, valid j y qy] at hv gv
    have e : u = s := gv.symm.trans hv
    exact ⟨t, e ▸ g⟩
  choose s hs using first
  have same (i j : X) (ne : P i ≠ P j) (y : Y) :
      D i y - s i * P i y = D j y - s j * P j y := by
    obtain ⟨t, g⟩ := hs i j ne
    obtain ⟨_, h⟩ := hs j i (Ne.symm ne)
    obtain ⟨z, pz, qz⟩ := pair i j ne 0 1
    have gv := g z
    have hv := h z
    simp [pz, qz, valid i z pz] at gv hv
    have e : t = -s j := by
      rw [← hv, ← gv]
      exact (show ∀ u : Bit, u = -u by decide) _
    have yy := g y
    rw [e] at yy
    calc
      _ = D i y - D j y - s i * P i y + D j y := by ring
      _ = _ := by rw [yy]; ring
  refine ⟨s, fun i j y => ?_⟩
  by_cases h : P i = P j
  · obtain ⟨k, ik⟩ := other i
    exact (same i k ik y).trans (same j k (by rw [← h]; exact ik) y).symm
  · exact same i j h y

#print axioms planes
#print axioms normalize
end CommonOffset
