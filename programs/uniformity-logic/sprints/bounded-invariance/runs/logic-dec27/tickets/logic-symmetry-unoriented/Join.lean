import Std

namespace Join

def near (a b : Nat) := a + 1 = b ∨ b + 1 = a

/- Walks in either direction use the ranks of the promised path.
   Only the values with index at most m occur, for word length m+1. -/
def Up (m : Nat) (f : Nat → Nat) := ∀ i, i ≤ m → f i = f 0 + i
def Down (m : Nat) (f : Nat → Nat) := ∀ i, i ≤ m → f i + i = f 0

theorem walk (m : Nat) (f : Nat → Nat)
    (adj : ∀ i, i < m → near (f i) (f (i+1)))
    (inj : ∀ i j, i ≤ m → j ≤ m → f i = f j → i = j) :
    Up m f ∨ Down m f := by
  induction m with
  | zero => left; intro i hi; simp [Nat.eq_zero_of_le_zero hi]
  | succ m ih =>
    have last := adj m (by omega)
    unfold near at last
    by_cases z : m = 0
    · subst m
      change f 0 + 1 = f 1 ∨ f 1 + 1 = f 0 at last
      rcases last with h|h
      · left
        intro i hi
        rcases (show i = 0 ∨ i = 1 by omega) with h'|h' <;> subst i <;> omega
      · right
        intro i hi
        rcases (show i = 0 ∨ i = 1 by omega) with h'|h' <;> subst i <;> omega
    have ne : f (m-1) ≠ f (m+1) := fun h => by
      have := inj _ _ (by omega) (by omega) h
      omega
    rcases ih (fun i h => adj i (by omega))
        (fun i j a b => inj i j (by omega) (by omega)) with u|d
    · left
      intro i hi
      by_cases b : i ≤ m
      · exact u i b
      · have := u m (by omega)
        have := u (m-1) (by omega)
        rw [show i = m+1 by omega]
        omega
    · right
      intro i hi
      by_cases b : i ≤ m
      · exact d i b
      · have := d m (by omega)
        have := d (m-1) (by omega)
        rw [show i = m+1 by omega]
        omega

variable {V : Type} {m : Nat} {T : V → V → Prop} {f : V → Nat → Nat}

/-- The quotient of a connected graph is connected. We use cut form. -/
def Cuts (T : V → V → Prop) :=
  ∀ P : V → Prop, ∀ x y, P x → ¬ P y →
    ∃ u v, P u ∧ ¬ P v ∧ (T u v ∨ T v u)

/-- Given vertex membership at each successive rank, a change of block
    must be an interblock edge in one of the two directions. -/
theorem quotient (block : Nat → V) (n : Nat)
    (covers : ∀ x, ∃ i, i < n ∧ block i = x)
    (boundary : ∀ i, i+1 < n → block i = block (i+1) ∨
      T (block i) (block (i+1)) ∨ T (block (i+1)) (block i)) :
    Cuts T := by
  intro P x y hx hy
  apply Classical.byContradiction
  intro no
  have agree : ∀ i, i < n → (P (block i) ↔ P (block 0)) := by
    intro i
    induction i with
    | zero => exact fun _ => Iff.rfl
    | succ i ih =>
      intro h
      rw [← ih (by omega)]
      rcases boundary i h with e | e
      · rw [e]
      · constructor
        · intro a
          exact Classical.byContradiction (fun b => no ⟨_,_,a,b,e.symm⟩)
        · intro a
          exact Classical.byContradiction (fun b => no ⟨_,_,a,b,e⟩)
  obtain ⟨i,hi,rfl⟩ := covers x
  obtain ⟨j,hj,rfl⟩ := covers y
  exact hy ((agree j hj).mpr ((agree i hi).mp hx))

def Next (r : V → Nat) (x y : V) :=
  r x < r y ∧ ∀ z, r x < r z → r y ≤ r z

theorem chain (r : V → Nat) (cuts : Cuts T)
    (inj : ∀ x y, r x = r y → x = y)
    (gap : ∀ x y, r x < r y → r x + m < r y)
    (jump : ∀ x y, T x y → r x + m + 1 = r y) :
    ∀ x y, T x y ↔ Next r x y := by
  intro x y
  constructor
  · intro h
    have := jump _ _ h
    exact ⟨by omega, fun z hz => by have := gap _ _ hz; omega⟩
  · rintro ⟨xy, first⟩
    obtain ⟨u,v,hu,hv,e⟩ := cuts (fun z => r z ≤ r x) x y (by omega) (by omega)
    change r u ≤ r x at hu
    change ¬ r v ≤ r x at hv
    have fy := first v (by omega)
    rcases e with e|e
    · have := jump _ _ e
      have gy := gap _ _ xy
      have ux := inj u x (by omega)
      have vy := inj v y (by omega)
      exact ux ▸ vy ▸ e
    · have := jump _ _ e
      omega

/-- All assumptions refer to the roles after guarding. Each representative
    has distinct word positions at the given ranks, consecutive positions are
    adjacent and any directed link joins last to first. -/
theorem decode (hm : 2 ≤ m)
    (disjoint : ∀ x y i j, i ≤ m → j ≤ m → f x i = f y j → x = y ∧ i = j)
    (adj : ∀ x i, i < m → near (f x i) (f x (i+1)))
    (link : ∀ x y, T x y → near (f x m) (f y 0)) (conn : Cuts T) :
    (∀ x y, T x y ↔ Next (fun z => f z 0) x y) ∨
    (∀ x y, T x y ↔ Next (fun z => f z 0) y x) := by
  have dir (x : V) : Up m (f x) ∨ Down m (f x) :=
    walk m _ (adj x) (fun i j hi hj h => (disjoint x x i j hi hj h).2)
  have join (x y : V) (h : T x y) :
      (Up m (f x) ∧ Up m (f y) ∧ f x 0 + m + 1 = f y 0) ∨
      (Down m (f x) ∧ Down m (f y) ∧ f y 0 + m + 1 = f x 0) := by
    have p : f x (m-1) ≠ f y 0 := fun e => by
      have := (disjoint x y _ _ (by omega) (by omega) e).2
      omega
    have q : f x m ≠ f y 1 := fun e => by
      have := (disjoint x y _ _ (by omega) (by omega) e).2
      omega
    have e := link x y h
    unfold near at e
    rcases dir x with a|a <;> rcases dir y with b|b <;>
      have h₁ := a m (by omega) <;> have h₂ := a (m-1) (by omega) <;>
      have h₃ := b 1 (by omega)
    · exact .inl ⟨a,b,by omega⟩
    · omega
    · omega
    · exact .inr ⟨a,b,by omega⟩
  have exclusive (x : V) (u : Up m (f x)) (d : Down m (f x)) : False := by
    have := u m (by omega)
    have := d m (by omega)
    omega
  have inj (x y : V) (e : f x 0 = f y 0) : x = y :=
    (disjoint x y _ _ (by omega) (by omega) e).1
  by_cases pos : ∀ x, Up m (f x)
  · left
    apply chain (m := m) _ conn inj
    · intro x y e
      apply Classical.byContradiction
      intro bad
      have a := pos x (f y 0 - f x 0) (by omega)
      have c := disjoint x y (f y 0 - f x 0) 0 (by omega) (by omega) (by omega)
      omega
    · intro x y e
      rcases join x y e with a|a
      · exact a.2.2
      · exact (exclusive x (pos x) a.1).elim
  · have neg (x : V) : Down m (f x) := by
      rcases dir x with hx|hx
      · exfalso
        apply pos
        intro y
        apply Classical.byContradiction
        intro hy
        obtain ⟨u,v,hu,hv,e⟩ := conn (fun z => Up m (f z)) x y hx hy
        rcases e with e|e
        · rcases join u v e with a|a
          · exact hv a.2.1
          · exact exclusive u hu a.1
        · rcases join v u e with a|a
          · exact hv a.1
          · exact exclusive u hu a.2.1
      · exact hx
    have rev : Cuts (fun x y => T y x) := by
      intro p a b ha hb
      obtain ⟨u,v,h,k,e⟩ := conn p a b ha hb
      exact ⟨u,v,h,k,e.symm⟩
    right
    suffices h : ∀ x y, T y x ↔ Next (fun z => f z 0) x y from fun x y => h y x
    apply chain (m := m) _ rev inj
    · intro x y e
      apply Classical.byContradiction
      intro bad
      have a := neg y (f y 0 - f x 0) (by omega)
      have c := disjoint x y 0 (f y 0 - f x 0) (by omega) (by omega) (by omega)
      omega
    · intro x y e
      rcases join y x e with a|a
      · exact (exclusive y a.1 (neg y)).elim
      · exact a.2.2

#print axioms decode
#print axioms quotient
end Join
