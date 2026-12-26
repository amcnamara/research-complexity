import Std

/- Selector and prefix comparisons for (15), and the injectivity used in (16).
   Zero-based indexing. All sequences are restricted by the stated bound. -/
namespace Address

abbrev Bits := Nat → Bool

def value (z : Bits) : Nat → Nat
  | 0 => 0
  | i+1 => 2*value z i + (z i).toNat

def key (t : Bits) := value (fun i => !t i)
def row (t z : Bits) (h : Nat → Prop) (i : Nat) :=
  value z i > key t i ∨ (value z i = key t i ∧ h i)
def multi (b : Nat) (p : Bits) :=
  ∃ i j, i < b ∧ j < b ∧ i ≠ j ∧ p i = true ∧ p j = true
def answer (b : Nat) (t p z : Bits) (h : Nat → Prop) :=
  multi b p ∨ ∃ i, i < b ∧ p i = true ∧ row t z h i

variable {t u z a p q : Bits} {i j b : Nat}

theorem before (same : ∀ l, l < j → t l = u l) (ij : i ≤ j) :
    key t i = key u i := by
  induction i with
  | zero => rfl
  | succ i ih =>
    change 2*key t i + (!t i).toNat = 2*key u i + (!u i).toNat
    rw [ih (by omega),same i (by omega)]

theorem later (same : ∀ l, l < j → t l = u l)
    (lo : t j = false) (hi : u j = true) (ij : j < i) :
    key u i < key t i := by
  induction i with
  | zero => omega
  | succ i ih =>
    change 2*key u i + (!u i).toNat < 2*key t i + (!t i).toNat
    by_cases here : j = i
    · subst i
      rw [before same (Nat.le_refl _),lo,hi]
      simp
    have prev := ih (by omega)
    cases t i <;> cases u i <;> simp <;> omega

theorem ordered (port : ∀ l, l < b → z l = true → a l = true)
    (ib : i ≤ b) : value z i ≤ value a i := by
  induction i with
  | zero => exact Nat.le_refl _
  | succ i ih =>
    have e := ih (by omega)
    have f := port i (by omega)
    rw [value,value]
    cases x : z i <;> cases y : a i <;> simp [x,y] at f ⊢ <;> omega

/-- A drop for arbitrary ordered selectors and ordered addresses must be
    caused by the data at the first differing index, even if the later
    data functions are unrelated. -/
theorem isolate {h k : Nat → Prop} (same : ∀ l, l < j → t l = u l)
    (lo : t j = false) (hi : u j = true)
    (sel : ∀ l, l < b → p l = true → q l = true)
    (port : ∀ l, l < b → z l = true → a l = true)
    (prior : ∀ l, l < j → h l → k l)
    (on : answer b t p z h) (off : ¬answer b u q a k) :
    j < b ∧ p j = true ∧ value z j = key t j ∧ value a j = key u j ∧ h j ∧ ¬k j := by
  rcases on with many | ⟨i,ib,active,ok⟩
  · obtain ⟨v,w,vb,wb,ne,pv,pw⟩ := many
    exact False.elim (off (.inl ⟨v,w,vb,wb,ne,sel _ vb pv,sel _ wb pw⟩))
  have no : ¬row u a k i := fun e => off (.inr ⟨i,ib,sel i ib active,e⟩)
  have ord := ordered port (Nat.le_of_lt ib)
  have upper : value a i ≤ key u i := Nat.le_of_not_gt fun g => no (.inl g)
  have lower : key t i ≤ value z i := ok.elim Nat.le_of_lt (fun r => Nat.le_of_eq r.1.symm)
  have bound : i ≤ j := Nat.le_of_not_gt fun gt => by
    have := later same lo hi gt
    omega
  have equal := before same bound
  have zt : value z i = key t i := by omega
  have au : value a i = key u i := by omega
  have left : h i := ok.elim (by intro g; omega) (fun r => r.2)
  have right : ¬k i := fun e => no (.inr ⟨au,e⟩)
  have eq : i = j := by
    by_cases less : i < j
    · exact False.elim (right (prior i less left))
    omega
  subst i
  exact ⟨ib,active,zt,au,left,right⟩

def mistake (predict : Nat → Nat → Bool) (t : Bits) (i : Nat) :=
  xor (predict i (value t i)) (t i)

/-- An entry's predictions may adapt to the entire true prefix. -/
theorem recover (predict : Nat → Nat → Bool)
    (same : ∀ i, i < b → mistake predict t i = mistake predict u i) :
    ∀ i, i < b → t i = u i := by
  have aux : ∀ n, n ≤ b → value t n = value u n ∧ ∀ i, i < n → t i = u i := by
    intro n
    induction n with
    | zero => exact fun _ => ⟨rfl, by intro i h; omega⟩
    | succ n ih =>
      intro le
      obtain ⟨prev,prior⟩ := ih (by omega)
      have e := same n le
      unfold mistake at e
      rw [prev] at e
      have eq : t n = u n := by
        cases h : predict n (value u n) <;> cases x : t n <;> cases y : u n <;>
          simp [h,x,y] at e ⊢
      refine ⟨by rw [value,value,prev,eq],?_⟩
      intro i hi
      by_cases a : i < n
      · exact prior i a
      have : i = n := by omega
      exact this.symm ▸ eq
  exact (aux b (Nat.le_refl _)).2

#print axioms isolate
#print axioms recover
end Address
