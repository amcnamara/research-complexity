import Std

/- Two wires per bit. A missing bit has neither wire and a contradiction
   may have both. Firing a rule adds wires and never clears a wire. -/
namespace SharingCheck

variable {V : Type}
abbrev State (V : Type) := V → Bool → Prop
abbrev Rule (V : Type) := V → List V → Prop

def le (s t : State V) : Prop := ∀ i b, s i b → t i b
def has (s : State V) (i : V) : Prop := ∃ b, s i b
def sound (s : State V) (x : V → Bool) : Prop := ∀ i b, s i b → b = x i

def value (x : V → Bool) : List V → Bool
  | [] => false
  | i :: is => x i ^^ value x is

def signs (s : State V) : List V → Bool → Prop
  | [], b => b = false
  | i :: is, b => ∃ u v, s i u ∧ signs s is v ∧ b = (u ^^ v)

def step (r : Rule V) (s : State V) : State V :=
  fun i b => s i b ∨ ∃ l, r i l ∧ signs s l b

def run (r : Rule V) (s : State V) : Nat → State V
  | 0 => s
  | k+1 => run r (step r s) k

theorem signsLe {s t : State V} (h : le s t) (l : List V) (b : Bool)
    (v : signs s l b) : signs t l b := by
  induction l generalizing b with
  | nil => exact v
  | cons i is ih =>
    obtain ⟨u,w,a,c,e⟩ := v
    exact ⟨u,w,h i u a,ih w c,e⟩

theorem positive (r : Rule V) (k : Nat) {s t : State V} (h : le s t) :
    le (run r s k) (run r t k) := by
  induction k generalizing s t with
  | zero => exact h
  | succ k ih =>
    apply ih (s := step r s) (t := step r t)
    intro i b y
    rcases y with v | ⟨l,rl,a⟩
    · exact Or.inl (h i b v)
    · exact Or.inr ⟨l,rl,signsLe h l b a⟩

theorem signsSound {s : State V} {x : V → Bool} (ok : sound s x)
    (l : List V) (b : Bool) (v : signs s l b) : b = value x l := by
  induction l generalizing b with
  | nil => exact v
  | cons i is ih =>
    obtain ⟨u,w,a,c,e⟩ := v
    rw [e, ok i u a, ih w c]
    rfl

theorem faithful (r : Rule V) (k : Nat) (x : V → Bool)
    (valid : ∀ i l, r i l → value x l = x i)
    (s : State V) (ok : sound s x) : sound (run r s k) x := by
  induction k generalizing s with
  | zero => exact ok
  | succ k ih =>
    apply ih (step r s)
    intro i b y
    rcases y with v | ⟨l,rl,a⟩
    · exact ok i b v
    · exact (signsSound ok l b a).trans (valid i l rl)

theorem signsPresent (s : State V) (l : List V) (ok : ∀ i ∈ l, has s i) :
    ∃ b, signs s l b := by
  induction l with
  | nil => exact ⟨false, rfl⟩
  | cons i is ih =>
    obtain ⟨u,hu⟩ := ok i List.mem_cons_self
    obtain ⟨v,hv⟩ := ih (fun j hj => ok j (List.mem_cons_of_mem i hj))
    exact ⟨u ^^ v,u,v,hu,hv,rfl⟩

-- Every nonempty subset of a list of possible erasures has a
-- variable whose check uses only other variables outside that subset.
def isolated (r : Rule V) (holes : List V) : Prop :=
  ∀ B : V → Prop, (∀ i, B i → i ∈ holes) → (∃ i, B i) →
    ∃ i l, B i ∧ r i l ∧ ∀ j ∈ l, ¬B j

theorem complete (r : Rule V) (k : Nat) (s : State V) (holes : List V)
    (small : holes.length ≤ k) (cover : ∀ i, ¬has s i → i ∈ holes)
    (good : isolated r holes) : ∀ i, has (run r s k) i := by
  classical
  induction k generalizing s holes with
  | zero =>
    intro i
    change has s i
    apply Classical.byContradiction
    intro absent
    have := cover i absent
    cases holes <;> simp_all
  | succ k ih =>
    change ∀ i, has (run r (step r s) k) i
    by_cases gap : ∃ i, ¬has s i
    · obtain ⟨v,l,miss,rule,rest⟩ := good (fun i => ¬has s i) cover gap
      obtain ⟨b,hb⟩ := signsPresent s l (fun j hj => by exact Classical.byContradiction (rest j hj))
      have filled : has (step r s) v := ⟨b,Or.inr ⟨l,rule,hb⟩⟩
      apply ih _ (holes.erase v)
      · rw [List.length_erase_of_mem (cover v miss)]
        omega
      · intro i no
        have ne : i ≠ v := by rintro rfl; exact no filled
        apply (List.mem_erase_of_ne ne).mpr
        apply cover
        rintro ⟨c,hc⟩
        exact no ⟨c,Or.inl hc⟩
      · exact fun B sub => good B (fun i bi => List.mem_of_mem_erase (sub i bi))
    · apply ih _ []
      · simp
      · intro i no
        exact False.elim (gap ⟨i,fun ⟨b,h⟩ => no ⟨b,Or.inl h⟩⟩)
      · rintro B sub ⟨i,h⟩
        have := sub i h
        simp at this

-- With no consistency assumption, keep one arbitrary available sign
-- per bit. Any positive test valid on all precise signs still passes.
theorem malformed (s : State V) (ready : ∀ i, has s i)
    (test : State V → Prop) (inc : ∀ u v, le u v → test u → test v)
    (sure : ∀ x : V → Bool, test (fun i b => b = x i)) : test s := by
  let x i := Classical.choose (ready i)
  refine inc _ _ ?_ (sure x)
  intro i b h
  rw [h]
  exact Classical.choose_spec (ready i)

#print axioms positive
#print axioms faithful
#print axioms complete
#print axioms malformed
end SharingCheck
