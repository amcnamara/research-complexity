import Std

/-! The addresses in projections.md form a functional digraph once the
mask functions and hypothetical pattern are fixed. Use a self-loop for
a missing arrow. Only edges between distinct vertices need a color test. -/
namespace AddressArrows

variable {V : Type} [DecidableEq V]

def mass (l r : List V) := (l.map (fun v => r.count v)).sum

theorem increment (l r : List V) (v : V) :
    mass l (v :: r) = mass l r + l.count v := by
  induction l with
  | nil => simp [mass]
  | cons x l ih =>
    by_cases h : x = v
    · subst x
      simp only [mass, List.map_cons, List.sum_cons, List.count_cons,
        beq_self_eq_true, ↓reduceIte] at *
      omega
    · have f := Ne.symm h
      simp [mass, List.count_cons, h, f] at *
      omega

theorem once (l : List V) (hl : l.Nodup) (v : V) : l.count v ≤ 1 := by
  induction l with
  | nil => simp
  | cons x l ih =>
    obtain ⟨h,t⟩ := List.nodup_cons.mp hl
    by_cases e : x = v
    · subst x
      simp [List.count_cons, List.count_eq_zero_of_not_mem h]
    · simpa [List.count_cons, e] using ih t

theorem total (l r : List V) (hl : l.Nodup) : mass l r ≤ r.length := by
  induction r with
  | nil =>
    induction l with
    | nil => simp [mass]
    | cons v l ih => simpa [mass] using ih (List.nodup_cons.mp hl).2
  | cons v r ih =>
    rw [increment, List.length_cons]
    exact Nat.add_le_add ih (once _ hl _)

theorem low (l r : List V) (hm : mass l r < 2 * l.length) :
    ∃ v ∈ l, r.count v ≤ 1 := by
  induction l with
  | nil => simp at hm
  | cons x l ih =>
    by_cases e : r.count x ≤ 1
    · exact ⟨x, by simp, e⟩
    · have q : mass l r < 2*l.length := by
        change r.count x + mass l r < 2 * (l.length + 1) at hm
        omega
      obtain ⟨v,hv,b⟩ := ih q
      exact ⟨v, List.mem_cons_of_mem _ hv, b⟩

theorem unique (f : V → V) (v : V) (l : List V) (small : (l.map f).count v ≤ 1)
    (x y : V) (hx : x ∈ l) (hy : y ∈ l) (a : f x = v) (b : f y = v) :
    x = y := by
  induction l with
  | nil => simp at hx
  | cons z l ih =>
    rw [List.map_cons, List.count_cons] at small
    have sm : (l.map f).count v ≤ 1 := by omega
    rcases List.mem_cons.mp hx with rfl | hx' <;> rcases List.mem_cons.mp hy with rfl | hy'
    · rfl
    · have h := List.count_pos_iff.mpr (List.mem_map.mpr ⟨y, hy', b⟩ : v ∈ l.map f)
      simp [a] at small
      omega
    · have h := List.count_pos_iff.mpr (List.mem_map.mpr ⟨x, hx', a⟩ : v ∈ l.map f)
      simp [b] at small
      omega
    · exact ih sm hx' hy'

theorem spare (a b : Fin 3) : ∃ c : Fin 3, c ≠ a ∧ c ≠ b := by
  by_cases h : (0 : Fin 3) ≠ a ∧ (0 : Fin 3) ≠ b
  · exact ⟨0,h⟩
  by_cases k : (1 : Fin 3) ≠ a ∧ (1 : Fin 3) ≠ b
  · exact ⟨1,k⟩
  exact ⟨2,by omega⟩

theorem color (f : V → V) (n : Nat) (l : List V) (hl : l.Nodup) (size : l.length ≤ n) :
    ∃ c : V → Fin 3, ∀ x ∈ l, f x ∈ l → f x ≠ x → c x ≠ c (f x) := by
  induction n generalizing l with
  | zero =>
    have e : l = [] := List.length_eq_zero_iff.mp (Nat.eq_zero_of_le_zero size)
    subst l
    exact ⟨fun _ => 0, by simp⟩
  | succ n ih =>
    by_cases empty : l = []
    · subst l
      exact ⟨fun _ => 0, by simp⟩
    have pos : 0 < l.length := by
      have hn : l.length ≠ 0 := fun h => empty (List.length_eq_zero_iff.mp h)
      omega
    have t := total l (l.map f) hl
    rw [List.length_map] at t
    obtain ⟨v,hv,b⟩ := low l (l.map f) (by omega)
    obtain ⟨c,hc⟩ := ih (l.erase v) (hl.erase _) (by rw [List.length_erase_of_mem hv]; omega)
    have pre : ∃ a, ∀ x ∈ l, f x = v → c x = a := by
      classical
      by_cases any : ∃ y ∈ l, f y = v
      · obtain ⟨y,hy,eq⟩ := any
        exact ⟨c y, fun x hx e => congrArg c (unique f v l b x y hx hy e eq)⟩
      · exact ⟨0, fun x hx e => False.elim (any ⟨x,hx,e⟩)⟩
    obtain ⟨a,ha⟩ := pre
    obtain ⟨z,zo,zi⟩ := spare (c (f v)) a
    refine ⟨fun y => if y = v then z else c y, ?_⟩
    intro x hx hfx ne
    by_cases eq : x = v
    · subst x
      simpa [ne] using zo
    · by_cases out : f x = v
      · simpa [eq, out, ha x hx out] using Ne.symm zi
      · simpa [eq, out] using hc x ((List.mem_erase_of_ne eq).mpr hx)
          ((List.mem_erase_of_ne out).mpr hfx) ne

#print axioms color
end AddressArrows
