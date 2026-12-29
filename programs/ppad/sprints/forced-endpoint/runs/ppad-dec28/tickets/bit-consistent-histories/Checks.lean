import Std

namespace Checks

variable {A : Type}

/-- A list containing every member of a duplicate-free list is at least
    as long, even when the cover itself has repetitions. -/
theorem count [DecidableEq A] (need cover : List A) (nd : need.Nodup)
    (all : ∀ a ∈ need, a ∈ cover) : need.length ≤ cover.length := by
  induction need generalizing cover with
  | nil => simp
  | cons a rest ih =>
    obtain ⟨nmem, nd'⟩ := List.nodup_cons.mp nd
    have ha := all a (by simp)
    have pos : 0 < cover.length := List.length_pos_of_mem ha
    have smaller : ∀ b ∈ rest, b ∈ cover.erase a := by
      intro b hb
      have ne : b ≠ a := by rintro rfl; exact nmem hb
      exact (List.mem_erase_of_ne ne).mpr (all b (List.mem_cons_of_mem a hb))
    have bound := ih _ nd' smaller
    rw [List.length_erase_of_mem ha] at bound
    simp only [List.length_cons]
    omega

theorem total (menus : List (List A)) (p : Nat)
    (each : ∀ m ∈ menus, m.length ≤ p) :
    menus.flatten.length ≤ menus.length * p := by
  induction menus with
  | nil => simp
  | cons head tail ih =>
    have h := each head (by simp)
    have t := ih (fun m hm => each m (List.mem_cons_of_mem head hm))
    rw [List.flatten_cons, List.length_append, List.length_cons, Nat.succ_mul]
    omega

/-- Conflict labels are original position pairs. A witness for each
    required pair has no other possible reason for rejection. There is
    no restriction on how the menu is selected. -/
theorem budget [DecidableEq A] {History : Type}
    (wrong : History → Prop) (fails : History → A → Prop)
    (need : List A) (menus : List (List A)) (s p : Nat)
    (nd : need.Nodup)
    (single : ∀ a ∈ need, ∃ h, wrong h ∧ ∀ b, fails h b → b = a)
    (safe : ∀ h, wrong h → ∃ menu ∈ menus, ∃ b ∈ menu, fails h b)
    (each : ∀ m ∈ menus, m.length ≤ p) (many : menus.length ≤ 2^s) :
    need.length ≤ 2^s * p := by
  have cover : ∀ a ∈ need, a ∈ menus.flatten := by
    intro a ha
    obtain ⟨h, hw, alone⟩ := single a ha
    obtain ⟨m, hm, b, hb, bad⟩ := safe h hw
    rw [alone b bad] at hb
    exact List.mem_flatten.mpr ⟨m, hm, hb⟩
  exact Nat.le_trans (count _ _ nd cover)
    (Nat.le_trans (total _ p each) (Nat.mul_le_mul_right p many))

#print axioms budget

end Checks
