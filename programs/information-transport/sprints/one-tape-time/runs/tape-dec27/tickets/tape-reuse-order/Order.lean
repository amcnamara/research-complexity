import Visit

/-! Order and agreement for an abstract visit record from the preceding ticket.
    The graph gap, the extraction of visits, and the record count are external. -/

open TapeReuse

namespace TapeOrder

variable {Tile Block Label Symbol Donor V : Type} [DecidableEq Label]

/-- Exact acceptance forces equality across all donors at any separated pair
    of positions at which valid accepting words have equal symbols. -/
theorem split_fixed (R : Record Tile Block Label Symbol)
    (x : Donor → Word Symbol) (s : Donor → Nat → Tape Tile Block)
    (init : Tape Tile Block)
    (start : ∀ d, s d 0 = init)
    (runs : ∀ d, Follows R (x d) (s d))
    (shared : ∀ t, t < R.count → ∀ d e,
      x d (R.cursor (t + 1)) = x e (R.cursor (t + 1)))
    (snap : ∀ t, t < R.count → ∀ w,
      R.window t w ≠ R.window (t + 1) w → ∀ d e, s d (t + 1) w = s e (t + 1) w)
    (i j : Nat) (split : R.owner i ≠ R.owner j)
    (legal : Word Symbol → Prop)
    (valid : ∀ d, legal (x d))
    (closed : ∀ pick, legal (mixWord R x pick))
    (sound : ∀ z u, legal z → u 0 = init → Follows R z u → z i = z j)
    (d e : Donor) : x d i = x e i := by
  let pick := fun c => if R.owner i = c then d else e
  have mixed := paste R x s init start runs shared snap pick
  have pair := sound _ _ (closed pick) mixed.1 mixed.2
  have cross : x d i = x e j := by simpa [mixWord, pick, split] using pair
  exact cross.trans (sound _ _ (valid e) (start e) (runs e)).symm

def diff (x y : Label) : Nat := if x = y then 0 else 1

/-- Count the changes on the n edges from position zero through position n. -/
def changes (a : Nat → Label) : Nat → Nat
  | 0 => 0
  | n + 1 => changes a n + diff (a n) (a (n+1))

theorem more (a : Nat → Label) {i j : Nat} (h : i ≤ j) :
    changes a i ≤ changes a j := by
  induction j with
  | zero => have : i = 0 := by omega
            subst i
            exact Nat.le_refl _
  | succ j ih =>
    by_cases he : i = j + 1
    · subst i
      exact Nat.le_refl _
    · rw [changes]
      exact Nat.le_trans (ih (by omega)) (Nat.le_add_right _ _)

theorem triangle (x y z : Label) : diff x z ≤ diff x y + diff y z := by
  unfold diff
  split <;> split <;> split <;> first | omega | simp_all

theorem from_first (a : Nat → Label) (j : Nat) :
    diff (a 0) (a j) ≤ changes a j := by
  induction j with
  | zero => simp [changes, diff]
  | succ j ih =>
    rw [changes]
    exact Nat.le_trans (triangle _ (a j) _) (Nat.add_le_add_right ih _)

/-- Empty visits are allowed. A change uses up a new visit. -/
theorem visit_bound (R : Record Tile Block Label Symbol) (last : Nat)
    (visit : Nat → Nat)
    (ordered : ∀ i, i < last → visit i ≤ visit (i+1))
    (covers : ∀ i, i ≤ last → visit i < R.count ∧
      R.cursor (visit i) ≤ i ∧ i < R.cursor (visit i + 1)) :
    changes R.owner last < R.count := by
  have atVisit (i : Nat) (hi : i ≤ last) :
      R.owner i = R.window (visit i) (R.tile (visit i)) :=
    R.consumed _ (covers i hi).1 _ (covers i hi).2.1 (covers i hi).2.2
  have bound (n : Nat) (hn : n ≤ last) : changes R.owner n ≤ visit n := by
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih =>
      rw [changes, atVisit n (by omega), atVisit (n+1) hn]
      have prev := ih (by omega)
      have next := ordered n hn
      by_cases h : visit n = visit (n+1)
      · rw [h]
        simp [diff]
        omega
      · unfold diff
        split <;> omega
  exact Nat.lt_of_le_of_lt (bound last (by omega)) (covers last (by omega)).1

def total (vs : List V) (f : V → Nat) : Nat := (vs.map f).sum

@[simp] theorem total_nil (f : V → Nat) : total [] f = 0 := rfl

@[simp] theorem total_cons (v : V) (vs : List V) (f : V → Nat) :
    total (v :: vs) f = f v + total vs f := by simp [total]

theorem total_end (vs : List V) (v : V) (f : V → Nat) :
    total (vs ++ [v]) f = total vs f + f v := by
  induction vs with
  | nil => simp
  | cons x xs ih => simp [ih, Nat.add_assoc]

theorem perm_total {xs ys : List V} (h : xs.Perm ys) (f : V → Nat) :
    total xs f = total ys f := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp only [total_cons]; omega
  | trans _ _ hab hbc => exact hab.trans hbc

theorem reindex (vs : List V) (T : V → V) (h : (vs.map T).Perm vs) (f : V → Nat) :
    total vs (fun v => f (T v)) = total vs f := by
  simpa [total, Function.comp_def] using perm_total h f

theorem total_le (vs : List V) (e f g i j : V → Nat)
    (each : ∀ v, e v ≤ f v + g v + i v + j v) :
    total vs e ≤ total vs f + total vs g + total vs i + total vs j := by
  induction vs with
  | nil => simp
  | cons v vs ih =>
    simp only [total_cons]
    have := each v
    omega

def internal (vs : List V) (a : V → Nat → Label) :=
  total vs (fun v => changes (a v) 4)

def edges (vs : List V) (a : V → Nat → Label) (T : V → V) :=
  total vs (fun v => diff (a v 0) (a (T v) 0))

def splits (vs : List V) (a b : V → Nat → Label) (T : V → V) (j : Nat) :=
  total vs (fun v => diff (a v j) (b (T v) j))

/-- Charge a forward edge to two internal paths, its own split, or the
    identity split at the destination. Count each destination only once. -/
theorem single_port (vs : List V) (a b : V → Nat → Label)
    (T : V → V) (h : (vs.map T).Perm vs) (j : Nat) (hj : j ≤ 4) :
    edges vs a T ≤ internal vs a + internal vs b +
      splits vs a b T j + splits vs a b id 0 := by
  unfold edges internal splits
  rw [← reindex vs T h (fun v => changes (b v) 4),
      ← reindex vs T h (fun v => diff (a v 0) (b (id v) 0))]
  apply total_le
  intro v
  let u := T v
  have left := Nat.le_trans (from_first (a v) j) (more (a v) hj)
  have right := Nat.le_trans (from_first (b u) j) (more (b u) hj)
  have path := triangle (a v 0) (a v j) (a u 0)
  have path' := triangle (a v j) (b u j) (a u 0)
  have path'' := triangle (b u j) (b u 0) (a u 0)
  have sym (x y : Label) : diff x y = diff y x := by
    simp only [diff, eq_comm]
  rw [sym (b u j) (b u 0), sym (b u 0) (a u 0)] at path''
  change diff (a v 0) (a u 0) ≤ changes (a v) 4 + changes (b u) 4 +
    diff (a v j) (b u j) + diff (a u 0) (b u 0)
  omega

def bundle (word : Nat → Label) (base v j : Nat) : Label :=
  word (base + 5*v + j)

/-- The four edges per bundle use disjoint intervals of the input. -/
theorem inside (word : Nat → Label) (base p : Nat) :
    changes word base + internal (List.range p) (bundle word base) ≤
      changes word (base + 5*p) := by
  induction p with
  | zero => simp [internal]
  | succ p ih =>
    have chunk (n : Nat) : changes word (base + 5*p) +
        changes (bundle word base p) n = changes word (base + 5*p + n) := by
      induction n with
      | zero => simp [changes]
      | succ n ih' =>
        rw [changes, ← Nat.add_assoc, ih']
        rfl
    have eq : base + 5*(p+1) = base + 5*p + 5 := by omega
    unfold internal at *
    rw [List.range_succ, total_end, eq]
    have bound := more word (show base + 5*p + 4 ≤ base + 5*p + 5 by omega)
    have part := chunk 4
    omega

def crossings (vs : List V) (a : V → Nat → Label) (T : Nat → V → V) :=
  edges vs a (T 1) + edges vs a (T 2) + edges vs a (T 3) + edges vs a (T 4)

def lost (vs : List V) (a b : V → Nat → Label) (T : Nat → V → V) :=
  splits vs a b id 0 + splits vs a b (T 1) 1 + splits vs a b (T 2) 2 +
  splits vs a b (T 3) 3 + splits vs a b (T 4) 4

theorem ports (vs : List V) (a b : V → Nat → Label) (T : Nat → V → V)
    (bij : ∀ j, 1 ≤ j → j ≤ 4 → (vs.map (T j)).Perm vs) :
    crossings vs a T ≤ 4 * (internal vs a + internal vs b + lost vs a b T) := by
  have one := single_port vs a b (T 1) (bij 1 (by decide) (by decide)) 1 (by decide)
  have two := single_port vs a b (T 2) (bij 2 (by decide) (by decide)) 2 (by decide)
  have three := single_port vs a b (T 3) (bij 3 (by decide) (by decide)) 3 (by decide)
  have four := single_port vs a b (T 4) (bij 4 (by decide) (by decide)) 4 (by decide)
  unfold crossings lost
  omega

/-- If a graph forces enough bichromatic forward edges on the first anchors,
    the visit budget and the number of fixed seed bits cannot both be small.
    Base permits a common header included in the visits. -/
theorem order_bound (R : Record Tile Block Label Symbol)
    (base m p r : Nat) (fits : 5*p ≤ m) (budget : R.count ≤ r+1)
    (visit : Nat → Nat)
    (ordered : ∀ i, i < base + 2*m → visit i ≤ visit (i+1))
    (covers : ∀ i, i ≤ base + 2*m → visit i < R.count ∧
      R.cursor (visit i) ≤ i ∧ i < R.cursor (visit i + 1))
    (T : Nat → Nat → Nat)
    (bij : ∀ j, 1 ≤ j → j ≤ 4 → ((List.range p).map (T j)).Perm (List.range p))
    (gap : p < 5 * crossings (List.range p) (bundle R.owner base) T) :
    p < 20 * (r + lost (List.range p) (bundle R.owner base)
      (bundle R.owner (base+m)) T) := by
  have a := inside R.owner base p
  have b := inside R.owner (base+m) p
  have ab := more R.owner (show base + 5*p ≤ base+m by omega)
  have tail := more R.owner (show base+m + 5*p ≤ base + 2*m by omega)
  have cost := visit_bound R (base + 2*m) visit ordered covers
  have combine := ports (List.range p) (bundle R.owner base)
    (bundle R.owner (base+m)) T bij
  omega


/-- A fixed seed coordinate is counted once, at its first occurrence. -/
noncomputable def fixedBit (x : Donor → Word Symbol) (base i : Nat) : Nat := by
  classical
  exact if ∀ d e, x d (base+i) = x e (base+i) then 1 else 0

theorem total_step (f : Nat → Nat) (k : Nat) :
    total (List.range (k+1)) f = total (List.range k) f + f k := by
  rw [List.range_succ, total_end]

theorem total_more (f : Nat → Nat) {i j : Nat} (h : i ≤ j) :
    total (List.range i) f ≤ total (List.range j) f := by
  induction j with
  | zero =>
    have : i = 0 := by omega
    subst i
    exact Nat.le_refl _
  | succ j ih =>
    by_cases he : i = j + 1
    · subst i
      exact Nat.le_refl _
    · rw [total_step]
      exact Nat.le_trans (ih (by omega)) (Nat.le_add_right _ _)

def dest (T : Nat → Nat → Nat) (j : Nat) : Nat → Nat :=
  if j = 0 then id else T j

theorem count_lost (a b : Nat → Nat → Label) (T : Nat → Nat → Nat)
    (f : Nat → Nat) (p : Nat)
    (each : ∀ v, v < p → ∀ j, j ≤ 4 → diff (a v j) (b (dest T j v) j) ≤ f (5*v+j)) :
    lost (List.range p) a b T ≤ total (List.range (5*p)) f := by
  induction p with
  | zero => simp [lost, splits]
  | succ p ih =>
    have prev := ih (fun v hv => each v (by omega))
    have s0 := each p (by omega) 0 (by decide)
    have s1 := each p (by omega) 1 (by decide)
    have s2 := each p (by omega) 2 (by decide)
    have s3 := each p (by omega) 3 (by decide)
    have s4 := each p (by omega) 4 (by decide)
    simp [dest] at s0 s1 s2 s3 s4
    rw [Nat.mul_succ]
    simp only [lost, splits, total_step, id_eq] at prev ⊢
    omega

/-- The number of distinct seed positions fixed across the entire class of
    donors, plus the event budget, is greater than p / 20. -/
theorem fixed_budget (R : Record Tile Block Label Symbol)
    (base m p r : Nat) (fits : 5*p ≤ m) (budget : R.count ≤ r+1)
    (visit : Nat → Nat)
    (ordered : ∀ i, i < base + 2*m → visit i ≤ visit (i+1))
    (covers : ∀ i, i ≤ base + 2*m → visit i < R.count ∧
      R.cursor (visit i) ≤ i ∧ i < R.cursor (visit i + 1))
    (T : Nat → Nat → Nat)
    (bij : ∀ j, 1 ≤ j → j ≤ 4 → ((List.range p).map (T j)).Perm (List.range p))
    (gap : p < 5 * crossings (List.range p) (bundle R.owner base) T)
    (x : Donor → Word Symbol) (s : Donor → Nat → Tape Tile Block)
    (init : Tape Tile Block)
    (start : ∀ d, s d 0 = init)
    (runs : ∀ d, Follows R (x d) (s d))
    (shared : ∀ t, t < R.count → ∀ d e,
      x d (R.cursor (t + 1)) = x e (R.cursor (t + 1)))
    (snap : ∀ t, t < R.count → ∀ w,
      R.window t w ≠ R.window (t + 1) w → ∀ d e, s d (t + 1) w = s e (t + 1) w)
    (legal : Word Symbol → Prop)
    (valid : ∀ d, legal (x d))
    (closed : ∀ pick, legal (mixWord R x pick))
    (sound : ∀ z u, legal z → u 0 = init → Follows R z u → ∀ v, v < p →
      ∀ j, j ≤ 4 → z (base+5*v+j) = z (base+m+5*(dest T j v)+j)) :
    p < 20 * (r + total (List.range m) (fixedBit x base)) := by
  have trade := order_bound R base m p r fits budget visit ordered covers T bij gap
  have cost : lost (List.range p) (bundle R.owner base) (bundle R.owner (base+m)) T ≤
      total (List.range (5*p)) (fixedBit x base) := by
    apply count_lost
    intro v hv j hj
    unfold diff bundle
    split
    · exact Nat.zero_le _
    · rename_i hne
      have agree := split_fixed R x s init start runs shared snap _ _ hne
        legal valid closed (fun z u hz hu run => sound z u hz hu run v hv j hj)
      unfold fixedBit
      rw [← Nat.add_assoc base (5*v) j, if_pos agree]
      exact Nat.le_refl _
  have monotone := total_more (fixedBit x base) fits
  omega

#print axioms split_fixed
#print axioms visit_bound
#print axioms ports
#print axioms order_bound
#print axioms fixed_budget

end TapeOrder
