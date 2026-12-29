import Std

namespace GlobalBoxes

variable {A W I : Type} {l p v : Nat}

-- Hit d z means that the box with centre d contains the hidden index z.
def Cl (Hit : W → I → Prop) (xs : List W) (d : W) : Prop :=
  ∀ z, Hit d z → ∃ c ∈ xs, Hit c z

inductive Tree (A W : Type) (l : Nat) : Nat → Nat → Type where
  | leaf {p v} (xs : List W) (bound : xs.length ≤ l) : Tree A W l p v
  | ask {p v} (f : W → A) (go : A → Tree A W l p v) : Tree A W l (p+1) v
  | test {p v} (c : W) (no : Tree A W l p v) : Tree A W l p (v+1)

variable (Hit : W → I → Prop) (d : W) (z : I)

-- One witness d supplies every reply, including repeats.
def Wins : {p v : Nat} → Tree A W l p v → Prop
  | _, _, .leaf xs _ => ∃ c ∈ xs, Hit c z
  | _, _, .ask f go => Wins (go (f d))
  | _, _, .test c no => Hit c z ∨ Wins no

def path : {p v : Nat} → Tree A W l p v → List W
  | _, _, .leaf xs _ => xs
  | _, _, .ask f go => path (go (f d))
  | _, _, .test c no => c :: path no

theorem path_hit (t : Tree A W l p v) :
    Wins Hit d z t → ∃ c ∈ path d t, Hit c z := by
  induction t with
  | leaf _ _ => exact id
  | ask f go ih => exact ih (f d)
  | test c no ih =>
    rintro (yes | fail)
    · exact ⟨c, List.mem_cons_self, yes⟩
    obtain ⟨b,mem,h⟩ := ih fail
    exact ⟨b,List.mem_cons_of_mem _ mem,h⟩

theorem path_bound (t : Tree A W l p v) : (path d t).length ≤ v+l := by
  induction t with
  | leaf _ h => exact Nat.le_trans h (Nat.le_add_left _ _)
  | ask f go ih => exact ih (f d)
  | test c no ih =>
    simp only [path, List.length_cons]
    omega

variable (letters : List A)
def leaves : {p v : Nat} → Tree A W l p v → List (List W)
  | _, _, .leaf xs _ => [xs]
  | _, _, .ask _ go => letters.flatMap (fun a => leaves (go a))
  | _, _, .test c no => (leaves no).map (fun xs => c :: xs)

theorem path_mem (all : ∀ a, a ∈ letters) (t : Tree A W l p v) :
    path d t ∈ leaves letters t := by
  induction t with
  | leaf _ _ => exact List.mem_cons_self
  | ask f go ih => exact List.mem_flatMap.mpr ⟨f d,all _,ih (f d)⟩
  | test c no ih => exact List.mem_map.mpr ⟨_,ih,rfl⟩

private theorem flat_bound {B : Type} (xs : List A) (f : A → List B) (m : Nat)
    (h : ∀ a, (f a).length ≤ m) : (xs.flatMap f).length ≤ m * xs.length := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp only [List.flatMap_cons, List.length_append, List.length_cons, Nat.mul_succ]
    have := h a
    omega

theorem count (pos : 0 < letters.length) (t : Tree A W l p v) :
    (leaves letters t).length ≤ letters.length ^ p := by
  induction t with
  | @leaf p _ _ _ => exact Nat.pow_pos pos
  | @ask p _ f go ih =>
    rw [Nat.pow_succ]
    exact flat_bound letters (fun a => leaves letters (go a)) _ ih
  | test c no ih =>
    simpa only [leaves, List.length_map] using ih

theorem necessary (all : ∀ a, a ∈ letters) (pos : 0 < letters.length)
    (t : Tree A W l p v) (ok : ∀ w i, Hit w i → Wins Hit w i t) :
    ∃ lists : List (List W), lists.length ≤ letters.length ^ p ∧
      ∀ w, ∃ xs ∈ lists, xs.length ≤ v+l ∧ Cl Hit xs w := by
  refine ⟨leaves letters t, count letters pos t, fun w =>
    ⟨path w t,path_mem w letters all t,path_bound w t,?_⟩⟩
  exact fun i h => path_hit Hit w i t (ok w i h)

-- Split a word into one symbol and the remaining positions. A candidate
-- agreeing with the tested symbol in the split position cannot help.
def Split (Hit : W → I → Prop) (c : A × W) (i : A × I) :=
  c.1 ≠ i.1 ∧ Hit c.2 i.2

def dropDigit [DecidableEq A] (s : A) (xs : List (A × W)) :=
  (xs.filter (fun u => decide (u.1 ≠ s))).map Prod.snd

theorem slice [DecidableEq A] (xs : List (A × W)) (t s : A) (ne : t ≠ s)
    (h : Cl (Split Hit) xs (t,d)) : Cl Hit (dropDigit s xs) d := by
  intro i hi
  obtain ⟨c,mem,diff,good⟩ := h (s,i) ⟨ne,hi⟩
  exact ⟨c.2,List.mem_map.mpr ⟨c,List.mem_filter.mpr
    ⟨mem,decide_eq_true diff⟩,rfl⟩,good⟩

#print axioms necessary
#print axioms slice
end GlobalBoxes
