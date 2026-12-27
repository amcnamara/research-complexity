import Std

/-! The markers in (18)–(21) and the per-site guard implications for (22).
    The data pivot and the drawn vector are fixed throughout. -/
namespace AllPairs
open Classical

variable {V R : Type}

structure Word (V R : Type) where
  v : V → Prop
  p : R → Prop
  q : R → Prop

def sub (s t : Word V R) :=
  (∀ a, s.v a → t.v a) ∧ (∀ r, s.p r → t.p r) ∧ (∀ r, s.q r → t.q r)

abbrev LawAtom (V R : Type) := V → Word V R → Prop
def positive (b : LawAtom V R) := ∀ i s t, sub s t → b i s → b i t

def image (b : LawAtom V R) (t : Word V R) (i j : V) : Word V R :=
  { t with v := fun a => if a = i ∨ a = j then ¬b a t else t.v a }

variable (F : R → V → Prop)

def pair (i j : V) (a : V) := a = i ∨ a = j
def E (i j : V) (r : R) := F r i ∧ F r j
def hits (X : V → Prop) (r : R) := ∃ a, X a ∧ F r a

-- Required for each label and for the two endpoints themselves.
def separates (X : V → Prop) :=
  ∀ a b, a ≠ b → ¬X a → ¬X b → ∃ r, E F a b r ∧ ¬hits F X r

def K (t : Word V R) :=
  ∃ a b, a ≠ b ∧ t.v a ∧ t.v b ∧ ∀ r, E F a b r → t.p r

def L (t : Word V R) :=
  ∀ a b, a ≠ b → t.v a ∨ t.v b ∨ ∃ r, E F a b r ∧ t.q r

def lower (i j : V) (X : V → Prop) : Word V R :=
  ⟨X, E F i j, fun r => ¬hits F X r⟩
def upper (i j : V) (X : V → Prop) : Word V R :=
  ⟨fun a => ¬X a, hits F X, fun r => ¬E F i j r⟩

def gate (g : Prop) (t : Word V R) := K F t ∨ (g ∧ L F t)
def passes (g : Prop) (b : LawAtom V R) (t : Word V R) (i j : V) :=
  gate F g (image b t i j) ↔ gate F g t

variable {F} {X C : V → Prop} {i j k : V} {b : LawAtom V R} {g : Prop}

theorem comparable (F : R → V → Prop) (hx : X k) (hc : C j)
    (disj : ∀ a, X a → ¬C a) :
    sub (lower F i j X) (upper F i k C) := by
  refine ⟨disj, ?_, ?_⟩
  · exact fun _ h => ⟨j, hc, h.2⟩
  · exact fun _ h hk => h ⟨k, hx, hk.2⟩

theorem conflict (inc : positive b) (hx : X k) (hc : C j)
    (disj : ∀ a, X a → ¬C a) :
    ¬(b i (lower F i j X) ∧ ¬b i (upper F i k C)) := by
  exact fun h => h.2 (inc i _ _ (comparable F hx hc disj) h.1)

theorem lowerPivot (se : separates F (pair i j)) (sx : separates F X)
    (xi : ¬X i) (xj : ¬X j) : ¬K F (lower F i j X) ∧ L F (lower F i j X) := by
  have away : ∀ a, X a → ¬pair i j a := by
    rintro a ha (rfl | rfl)
    · exact xi ha
    · exact xj ha
  constructor
  · rintro ⟨a,c,ac,ha,hc,mask⟩
    obtain ⟨r,u,v⟩ := se a c ac (away a ha) (away c hc)
    exact v ⟨i, .inl rfl, (mask r u).1⟩
  · intro a c ac
    by_cases ha : X a
    · exact .inl ha
    by_cases hc : X c
    · exact .inr (.inl hc)
    exact .inr (.inr (sx a c ac ha hc))

theorem upperPivot (se : separates F (pair i j)) (sx : separates F X)
    (xi : ¬X i) (xj : ¬X j) : ¬K F (upper F i j X) ∧ L F (upper F i j X) := by
  have away : ∀ a, X a → ¬pair i j a := by
    rintro a ha (rfl | rfl)
    · exact xi ha
    · exact xj ha
  constructor
  · rintro ⟨a,c,ac,ha,hc,mask⟩
    obtain ⟨r,u,v⟩ := sx a c ac ha hc
    exact v (mask r u)
  · intro a c ac
    by_cases ha : X a
    · by_cases hc : X c
      · obtain ⟨r,u,v⟩ := se a c ac (away a ha) (away c hc)
        exact .inr (.inr ⟨r,u,fun w => v ⟨i, .inl rfl, w.1⟩⟩)
      · exact .inr (.inl hc)
    · exact .inl ha

theorem low (ij : i ≠ j) (se : separates F (pair i j)) (sx : separates F X)
    (xi : ¬X i) (xj : ¬X j) (off : ¬g)
    (ok : passes F g b (lower F i j X) i j) :
    b i (lower F i j X) ∨ b j (lower F i j X) := by
  by_cases bi : b i (lower F i j X)
  · exact .inl bi
  right
  apply Classical.byContradiction
  intro bj
  have hit : K F (image b (lower F i j X) i j) :=
    ⟨i,j,ij,by simp [image,bi],by simp [image,bj],fun _ h => h⟩
  exact (ok.mp (.inl hit)).elim (lowerPivot se sx xi xj).1 (fun h => off h.1)

theorem high (ij : i ≠ j) (se : separates F (pair i j)) (sx : separates F X)
    (xi : ¬X i) (xj : ¬X j) (on : g)
    (ok : passes F g b (upper F i j X) i j) :
    ¬b i (upper F i j X) ∨ ¬b j (upper F i j X) := by
  by_cases bi : b i (upper F i j X)
  · right
    intro bj
    let t := upper F i j X
    have vi : ¬(image b t i j).v i := by simp [image,t,bi]
    have vj : ¬(image b t i j).v j := by simp [image,t,bj]
    have dec : ∀ a, (image b t i j).v a → t.v a := by
      intro a h
      by_cases h₁ : a = i
      · subst a
        exact (vi h).elim
      by_cases h₂ : a = j
      · subst a
        exact (vj h).elim
      simpa [image,h₁,h₂] using h
    obtain ⟨noK,yesL⟩ := upperPivot se sx xi xj
    rcases ok.mpr (.inr ⟨on,yesL⟩) with ⟨a,c,ac,ha,hc,h⟩ | ⟨_,l⟩
    · exact noK ⟨a,c,ac,dec a ha,dec c hc,h⟩
    · rcases l i j ij with u | v | ⟨_,u,v⟩
      · exact vi u
      · exact vj v
      · exact v u
  · exact .inl bi

-- Integer mass units on a common denominator. The relevant sign has
-- coverage good, the opposite sign other. The numerator for correct
-- predictions with a fair choice of sign is good + (total - other).
theorem prediction (total good other bound margin : Nat)
    (cap : other ≤ total) (sumBound : good + other ≤ 2 * bound)
    (success : good ≥ bound + margin) :
    good + (total - other) ≥ total + 2 * margin := by omega


-- The union bound leading to (15), on finite lists of labels.
-- At each k in ks the chosen C k is a negative witness at partner j.
noncomputable def count {A : Type} (xs : List A) (p : A → Prop) : Nat :=
  (xs.map (fun x => if p x then 1 else 0)).sum

theorem unionCount {A : Type} (xs : List A) (p q r : A → Prop)
    (incl : ∀ x, p x → q x ∨ r x) :
    count xs p ≤ count xs q + count xs r := by
  induction xs with
  | nil => simp [count]
  | cons x xs ih =>
    have h : (if p x then 1 else 0 : Nat) ≤
        (if q x then 1 else 0) + (if r x then 1 else 0) := by
      by_cases hp : p x
      · rcases incl x hp with hq | hr
        · simp [hp,hq]
        · simp [hp,hr]
      · simp [hp]
    unfold count at *
    simp only [List.map_cons,List.sum_cons]
    omega

def witnessHit (W : V → V → Prop) (k : V) (X : V → Prop) :=
  X k ∧ ∃ a, X a ∧ W k a

theorem labelBound (inc : positive b) (labels : List (V → Prop)) (ks : List V)
    (W : V → V → Prop)
    (witness : ∀ k ∈ ks, W k j ∧ ¬b i (upper F i k (W k))) :
    count labels (fun X => b i (lower F i j X)) ≤
      count labels (fun X => ∀ k ∈ ks, ¬X k) +
      (ks.map (fun k => count labels (witnessHit W k))).sum := by
  -- A mark must either miss every witness index or cause an intersection.
  let mark := fun X => b i (lower F i j X)
  have split (ls : List V) (valid : ∀ k ∈ ls, W k j ∧ ¬b i (upper F i k (W k))) :
      ∀ X, mark X → (∀ k ∈ ls, ¬X k) ∨ ∃ k ∈ ls, witnessHit W k X := by
    intro X h
    by_cases avoid : ∀ k ∈ ls, ¬X k
    · exact .inl avoid
    right
    apply Classical.byContradiction
    intro none
    apply avoid
    intro k hk hx
    obtain ⟨hc,hb⟩ := valid k hk
    apply conflict inc hx hc _ ⟨h,hb⟩
    exact fun a ha hw => none ⟨k,hk,hx,a,ha,hw⟩
  have bound (ls : List V) :
      count labels (fun X => ∃ k ∈ ls, witnessHit W k X) ≤
      (ls.map (fun k => count labels (witnessHit W k))).sum := by
    induction ls with
    | nil =>
      simp [count]
      induction labels with
      | nil => rfl
      | cons _ _ ih => simpa using ih
    | cons k ls ih =>
      simp only [List.map_cons,List.sum_cons]
      refine Nat.le_trans (unionCount labels _ (witnessHit W k)
          (fun X => ∃ a ∈ ls, witnessHit W a X) ?_) (Nat.add_le_add_left ih _)
      rintro X ⟨a,ha,hx⟩
      rcases List.mem_cons.mp ha with rfl | hm
      · exact .inl hx
      · exact .inr ⟨a,hm,hx⟩
  exact Nat.le_trans (unionCount labels _ _ _ (split ks witness))
    (Nat.add_le_add_left (bound ks) _)

#print axioms labelBound
#print axioms comparable
#print axioms conflict
#print axioms lowerPivot
#print axioms upperPivot
#print axioms low
#print axioms high
#print axioms prediction
end AllPairs
