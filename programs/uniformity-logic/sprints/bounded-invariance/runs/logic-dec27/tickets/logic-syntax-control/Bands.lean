import Std

/- A finite height h can explain a failure at scale d exactly in the
   indicated interval. The machine argument supplying a finite list
   of such heights is in onset.md. -/
namespace ControlBands

def Covers (m h d : Nat) : Prop := d - d / m ≤ h ∧ h < d
def jump (m d : Nat) := (d * m) / (m - 1) + 1

theorem upper {m h d : Nat} (c : Covers m h d) :
    d * (m - 1) ≤ h * m := by
  have t := Nat.mul_le_mul_right m c.1
  rw [Nat.sub_mul] at t
  rw [Nat.mul_sub, Nat.mul_one]
  have u := Nat.div_mul_le_self d m
  omega

theorem different {m h h' d d' : Nat} (hm : 2 ≤ m)
    (old : Covers m h d) (new : Covers m h' d') (gap : jump m d ≤ d') :
    h' ≠ h := by
  intro same
  subst h'
  have hx : d * m < d' * (m - 1) :=
    (Nat.div_lt_iff_lt_mul (show 0 < m - 1 by omega)).mp gap
  have hy := upper new
  have hz := Nat.mul_le_mul_right m (Nat.le_of_lt old.2)
  omega

theorem revisions {m : Nat} (hm : 2 ≤ m) (heights failures : List Nat)
    (hit : ∀ d ∈ failures, ∃ h ∈ heights, Covers m h d)
    (spaced : failures.Pairwise (fun a b => jump m a ≤ b)) :
    failures.length ≤ heights.length := by
  induction failures generalizing heights with
  | nil => simp
  | cons d ds ih =>
    obtain ⟨h, hh, hd⟩ := hit d (by simp)
    obtain ⟨first, later⟩ := List.pairwise_cons.mp spaced
    have rest : ∀ t ∈ ds, ∃ u ∈ heights.erase h, Covers m u t := by
      intro t ht
      obtain ⟨u, hu, cu⟩ := hit t (by simp [ht])
      exact ⟨u, (List.mem_erase_of_ne (different hm hd cu (first t ht))).mpr hu, cu⟩
    have shorter := ih (heights.erase h) rest later
    rw [List.length_erase_of_mem hh] at shorter
    have nz : heights.length ≠ 0 := by
      intro z
      simp [List.length_eq_zero_iff.mp z] at hh
    rw [List.length_cons]
    omega

#print axioms upper
#print axioms different
#print axioms revisions

end ControlBands
