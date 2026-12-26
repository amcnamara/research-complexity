import Std

/- Disjoint images and simultaneous room for the anchor and row parts.
   The arithmetic adapts lb-native-density/Counts.lean at 5d1ccff69.
   The distinct-list comparison uses Star.fit from the same revision. -/
namespace Scattered

private theorem fit {X : Type} (xs ys : List X) (nd : xs.Nodup)
    (sub : ∀ x, x ∈ xs → x ∈ ys) : xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons a xs ih =>
    obtain ⟨out,tail⟩ := List.nodup_cons.mp nd
    have ha := sub a (by simp)
    have small := ih (ys.erase a) tail (by
      intro b hb
      have ne : b ≠ a := fun eq => out (eq ▸ hb)
      exact (List.mem_erase_of_ne ne).mpr (sub b (by simp [hb])))
    have pos := List.length_pos_of_mem ha
    rw [List.length_erase_of_mem ha] at small
    rw [List.length_cons]
    omega

/-- The same orientation works for every input. -/
theorem clean {Tag Word Input : Type} (tags : List Tag) (bad : List Word)
    (read : Word → Tag) (embed : Tag → Input → Word)
    (mark : ∀ a x, read (embed a x) = a)
    (nd : tags.Nodup) (few : bad.length < tags.length) :
    ∃ a ∈ tags, ∀ x, embed a x ∉ bad := by
  classical
  apply Classical.byContradiction
  intro none
  have sub : ∀ a, a ∈ tags → a ∈ bad.map read := by
    intro a ha
    apply Classical.byContradiction
    intro h
    exact none ⟨a, ha, fun x hx => h (List.mem_map.mpr ⟨_, hx, mark a x⟩)⟩
  have le := fit tags (bad.map read) nd sub
  rw [List.length_map] at le
  omega

theorem offsets {C b J N r i w : Nat} (lo : 3*(C+r+b) ≤ N)
    (hi : 2*N + 3*b ≤ 3*(C+J)) (left : N ≤ 3*w)
    (right : 3*w ≤ 2*N) (idx : i ≤ r) :
    C+b+i+(w-C-b-i) = w ∧ (w-C-b-i)+2*b ≤ J := by omega

theorem room {v h l : Nat} (hl : l ≤ 3*h) :
    v/128 + v/(384*h)*l ≤ v/64 := by
  have bound : v/(384*h)*l*128 ≤ v := by
    rw [Nat.mul_assoc]
    exact Nat.le_trans (Nat.mul_le_mul_left _ (show l * 128 ≤ 384*h by omega))
      (Nat.div_mul_le_self v (384*h))
  omega

theorem copies {v h P : Nat} (pos : 0 < h) (small : 384*h ≤ v)
    (many : 196608*h*P ≤ v*v) :
    P ≤ v/128 * (v/(384*h)) := by
  have ha : v ≤ 256*(v/128) := by omega
  have ht : 1 ≤ v/(384*h) := Nat.div_pos small (by omega)
  have lo : 384*h ≤ 384*h*(v/(384*h)) := by
    simpa only [Nat.mul_one] using Nat.mul_le_mul_left (384*h) ht
  have split := Nat.div_add_mod v (384*h)
  have rem := Nat.mod_lt v (show 0 < 384*h by omega)
  have hv : v ≤ 2*(384*h*(v/(384*h))) := by omega
  have sq := Nat.mul_le_mul ha hv
  have eq : 256*(v/128)*(2*(384*h*(v/(384*h)))) =
      196608*h*(v/128*(v/(384*h))) := by
    rw [show 196608 = 256 * 2 * 384 by decide]
    ac_rfl
  rw [eq] at sq
  exact Nat.le_of_mul_le_mul_left (Nat.le_trans many sq)
    (Nat.mul_pos (by decide) pos)

#print axioms clean
#print axioms offsets
#print axioms room
#print axioms copies
end Scattered
