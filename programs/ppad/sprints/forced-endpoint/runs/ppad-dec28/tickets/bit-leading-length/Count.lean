import Std

/- Conditional on all other selectors, each remaining gate can have
   one extra index of its own. The same small set covers the rest. -/
namespace Leading.Count

variable {X I G : Type}

open Classical in
noncomputable def tally (p : X → Prop) : List X → Nat
  | [] => 0
  | x :: xs => (if p x then 1 else 0) + tally p xs

theorem union (p q : X → Prop) (xs : List X) :
    tally (fun x => p x ∨ q x) xs ≤ tally p xs + tally q xs := by
  classical
  induction xs with
  | nil => simp [tally]
  | cons x xs ih =>
    by_cases hp : p x <;> by_cases hq : q x <;> simp [tally, hp, hq] <;> omega

def paid (x : X) (f g : X → I) (bs : List I) :=
  ∃ i ∈ bs, f x = i ∨ g x = i

theorem cost (f g : X → I) (xs : List X) (bs : List I) (width : Nat)
    (cap : ∀ i, tally (fun x => f x = i ∨ g x = i) xs ≤ width) :
    tally (fun x => paid x f g bs) xs ≤ bs.length * width := by
  classical
  induction bs with
  | nil =>
    have z : tally (fun _ : X => False) xs = 0 := by
      clear cap
      induction xs <;> simp_all [tally]
    simp [paid, z]
  | cons i bs ih =>
    have eq : (fun x => paid x f g (i :: bs)) =
        (fun x => (f x = i ∨ g x = i) ∨ paid x f g bs) := by
      funext x
      apply propext
      constructor
      · rintro ⟨j, hj, p⟩
        rcases List.mem_cons.mp hj with rfl|h
        · exact Or.inl p
        · exact Or.inr ⟨j,h,p⟩
      · rintro (p|⟨j,h,p⟩)
        · exact ⟨i, List.mem_cons_self, p⟩
        · exact ⟨j, List.mem_cons_of_mem _ h, p⟩
    rw [eq, List.length_cons, Nat.succ_mul]
    refine Nat.le_trans (union _ _ _) ?_
    have := cap i
    omega

def lost (f g : X → I) (gate : X → G) (seen : G → I → Prop) (x : X) :=
  ¬seen (gate x) (f x) ∨ ¬seen (gate x) (g x)

theorem budget (xs : List X) (f g : X → I) (gate : X → G)
    (bs : List I) (seen : G → I → Prop) (width : Nat)
    (cap : ∀ i, tally (fun x => f x = i ∨ g x = i) xs ≤ width)
    (distinct : ∀ x, f x ≠ g x)
    (extra : ∀ a i j, seen a i → seen a j → i ∉ bs → j ∉ bs → i = j) :
    xs.length ≤ bs.length * width + tally (lost f g gate seen) xs := by
  classical
  have either (x) : paid x f g bs ∨ lost f g gate seen x := by
    by_cases h : paid x f g bs
    · exact .inl h
    right
    by_cases h1 : seen (gate x) (f x)
    · exact .inr fun h2 => distinct x (extra _ _ _ h1 h2
        (fun hx => h ⟨f x,hx,Or.inl rfl⟩) (fun hx => h ⟨g x,hx,Or.inr rfl⟩))
    · exact .inl h1
  have all : tally (fun x => paid x f g bs ∨ lost f g gate seen x) xs = xs.length := by
    clear cap
    induction xs with
    | nil => simp [tally]
    | cons x xs ih => simp [tally, either x, ih, Nat.add_comm]
  rw [← all]
  exact Nat.le_trans (union _ _ _) (Nat.add_le_add_right (cost f g xs bs width cap) _)

#print axioms cost
#print axioms budget
end Leading.Count
