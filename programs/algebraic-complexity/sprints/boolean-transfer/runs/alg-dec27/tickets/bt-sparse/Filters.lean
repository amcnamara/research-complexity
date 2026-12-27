import Std

/-!
The high-filter expansion (8) over F₂, after applying the exterior
full-support tests. A monomial is represented by its list of interior
block weights. A list of monomials is summed by XOR at all ones.
-/

namespace SparseGrid

def parity {α : Type} (xs : List α) (f : α → Bool) : Bool :=
  xs.foldr (fun x t => f x ^^ t) false

variable {α β : Type}

theorem pcongr (xs : List α) {f g : α → Bool}
    (e : ∀ i ∈ xs, f i = g i) : parity xs f = parity xs g := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    change (f a ^^ parity xs f) = (g a ^^ parity xs g)
    rw [e a (by simp), ih (fun i h => e i (by simp [h]))]

theorem pappend (xs ys : List α) (f : α → Bool) :
    parity (xs ++ ys) f = (parity xs f ^^ parity ys f) := by
  induction xs with
  | nil => simp [parity]
  | cons a xs ih =>
    change (f a ^^ parity (xs ++ ys) f) = ((f a ^^ parity xs f) ^^ parity ys f)
    rw [ih, Bool.xor_assoc]

theorem pmap (xs : List α) (g : α → β) (f : β → Bool) (b : Bool)
    (h : α → Bool) (e : ∀ i, f (g i) = (b && h i)) :
    parity (xs.map g) f = (b && parity xs h) := by
  induction xs with
  | nil => simp [parity]
  | cons a xs ih =>
    change (f (g a) ^^ parity (xs.map g) f) = (b && (h a ^^ parity xs h))
    rw [e, ih]
    cases b <;> simp

theorem padd (xs : List α) (f g : α → Bool) :
    parity xs (fun i => f i ^^ g i) = (parity xs f ^^ parity xs g) := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    change ((f a ^^ g a) ^^ parity xs _) = ((f a ^^ parity xs f) ^^ (g a ^^ parity xs g))
    rw [ih]
    cases f a <;> cases g a <;> cases parity xs f <;> cases parity xs g <;> rfl

theorem swap (xs : List α) (ys : List β) (f : α → β → Bool) :
    parity xs (fun i => parity ys (f i)) =
      parity ys (fun j => parity xs (fun i => f i j)) := by
  induction xs with
  | nil =>
    change false = parity ys (fun _ => false)
    induction ys with
    | nil => rfl
    | cons a ys h =>
      change false = (false ^^ parity ys (fun _ => false))
      rw [← h]
      rfl
  | cons a xs ih =>
    change (parity ys (f a) ^^ parity xs _) =
      parity ys (fun j => f a j ^^ parity xs (fun i => f i j))
    rw [ih, padd]

/-- A false bit selects J (positive weight), a true bit selects H (> k). -/
def masks : Nat → List (List Bool)
  | 0 => [[]]
  | n+1 => ((masks n).map (false :: ·)) ++ ((masks n).map (true :: ·))

def fires (k : Nat) : List Nat → List Bool → Bool
  | [], [] => true
  | a :: w, false :: m => decide (0 < a) && fires k w m
  | a :: w, true :: m => decide (k < a) && fires k w m
  | _, _ => false

def low (k : Nat) (w : List Nat) : Bool :=
  w.all (fun i => decide (0 < i ∧ i ≤ k))

theorem oneBlock (a k : Nat) (b : Bool) :
    ((decide (0 < a) && b) ^^ (decide (k < a) && b)) =
    (decide (0 < a ∧ a ≤ k) && b) := by
  by_cases e : 0 < a
  · by_cases t : k < a
    · simp [e,t,Nat.not_le.mpr t]
    · simp [e,t,Nat.le_of_not_lt t]
  · have t : ¬ k < a := by omega
    simp [e,t]

theorem expand (k : Nat) (w : List Nat) :
    parity (masks w.length) (fires k w) = low k w := by
  induction w with
  | nil => rfl
  | cons a w ih =>
    rw [List.length_cons, masks, pappend,
        pmap (masks w.length) (false :: ·) (fires k (a :: w)) (decide (0 < a)) (fires k w) (fun _ => rfl),
        pmap (masks w.length) (true :: ·) (fires k (a :: w)) (decide (k < a)) (fires k w) (fun _ => rfl), ih, oneBlock]
    simp [low]

theorem charge (k : Nat) (w : List Nat) (m : List Bool)
    (e : fires k w m = true) :
    w.length + k * m.count true ≤ w.sum := by
  induction w generalizing m with
  | nil =>
    cases m with
    | nil => simp
    | cons => simp [fires] at e
  | cons a w ih =>
    cases m with
    | nil => simp [fires] at e
    | cons b m =>
      cases b <;> simp [fires] at e <;>
        have t := ih m e.2 <;> simp [List.count_cons, Nat.mul_add] <;> omega

def allowed (k h n : Nat) :=
  (masks n).filter (fun m => decide (k * m.count true ≤ h))

theorem discard (k h : Nat) (w : List Nat)
    (bound : w.sum ≤ w.length + h) (ms : List (List Bool)) :
    parity (ms.filter (fun m => decide (k * m.count true ≤ h))) (fires k w)
      = parity ms (fires k w) := by
  induction ms with
  | nil => rfl
  | cons m ms ih =>
    by_cases e : k * m.count true ≤ h
    · rw [List.filter_cons_of_pos (by simpa using e)]
      change (fires k w m ^^ parity (ms.filter (fun q => decide (k * q.count true ≤ h))) (fires k w)) =
        (fires k w m ^^ parity ms (fires k w))
      rw [ih]
    · have z : fires k w m = false := by
        cases t : fires k w m
        · rfl
        · have u := charge k w m t
          omega
      rw [List.filter_cons_of_neg (by simpa using e), ih]
      change _ = (fires k w m ^^ parity ms (fires k w))
      rw [z, Bool.false_xor]

/-- Apply to each matrix entry after cancellations. No bound on the
    degree of the summands used for rank accounting is assumed. -/
theorem filterExpansion (k h n : Nat) (terms : List (List Nat))
    (degree : ∀ w ∈ terms, w.length = n ∧ w.sum ≤ n + h) :
    parity terms (low k) =
      parity (allowed k h n) (fun m => parity terms (fun w => fires k w m)) := by
  rw [← swap terms (allowed k h n) (fires k)]
  apply pcongr
  intro w hw
  obtain ⟨en,hd⟩ := degree w hw
  rw [← en, allowed, discard k h w (by omega), expand]

#print axioms SparseGrid.filterExpansion
#print axioms SparseGrid.charge

end SparseGrid

/-!
Contraction step of (5)-(6) over the base field. Each table's samples
represent a linear functional by XOR. On its designated cheaper side
a basis of actual rows and reconstruction coefficients are given.
-/

namespace SparseGrid

variable {X A B : Type}

structure Step (X : Type) where
  samples : List X
  basis : List X
  weight : X → X → Bool
  left : Bool

def tuples (p : Step X → List X) : List (Step X) → List (List X)
  | [] => [[]]
  | s :: ss => (p s).flatMap (fun x => (tuples p ss).map (x :: ·))

theorem tupleCount (p : Step X → List X) (ss : List (Step X)) :
    (tuples p ss).length = ss.foldr (fun s n => (p s).length * n) 1 := by
  induction ss with
  | nil => simp [tuples]
  | cons s ss ih =>
    rw [tuples, List.foldr_cons, ← ih]
    generalize p s = xs
    induction xs with
    | nil => simp
    | cons x xs hx => simp [hx, Nat.succ_mul, Nat.add_comm]

theorem tupleSum (p : Step X → List X) (s : Step X) (ss : List (Step X))
    (f : List X → Bool) :
    parity (tuples p (s :: ss)) f =
    parity (p s) (fun x => parity (tuples p ss) (fun t => f (x :: t))) := by
  rw [tuples]
  generalize p s = xs
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.flatMap_cons, pappend, ih, pmap _ (x :: ·) f true
        (fun t => f (x :: t)) (fun _ => by simp)]
    simp [parity]

theorem weightOut (xs : List X) (f : X → Bool) (b : Bool) :
    parity xs (fun x => b && f x) = (b && parity xs f) := by
  induction xs with
  | nil => simp [parity]
  | cons x xs ih =>
    change ((b && f x) ^^ parity xs _) = (b && (f x ^^ parity xs f))
    rw [ih]
    cases b <;> simp

/-- The chosen reconstruction works for all other arguments on this side. -/
def hasBases (side : Bool) : List (Step X) → (List X → A → Bool) → Prop
  | [], _ => True
  | s :: ss, f =>
    (∀ x, hasBases side ss (fun t => f (x :: t))) ∧
    (s.left = side → ∀ x t a, f (x :: t) a =
        parity s.basis (fun z => s.weight x z && f (z :: t) a))

theorem stable (side : Bool) (ss : List (Step X)) (xs : List X) (w : X → Bool)
    (f : X → List X → A → Bool) (e : ∀ x, hasBases side ss (f x)) :
    hasBases side ss (fun t a => parity xs (fun x => w x && f x t a)) := by
  induction ss generalizing f with
  | nil => trivial
  | cons s ss ih =>
    simp only [hasBases] at e ⊢
    constructor
    · intro y
      exact ih (fun x t => f x (y :: t)) (fun x => (e x).1 y)
    · intro eq y t a
      simp only [← weightOut]
      rw [swap s.basis xs]
      apply pcongr
      intro x _
      rw [(e x).2 eq y t a, ← weightOut]
      apply pcongr
      intro z _
      cases s.weight y z <;> cases w x <;> cases f x (z :: t) a <;> rfl

def update (side : Bool) (s : Step X) (f : List X → A → Bool) (z : X)
    (t : List X) (a : A) : Bool :=
  if s.left = side then f (z :: t) a
  else parity s.samples (fun x => s.weight x z && f (x :: t) a)

theorem remain (side : Bool) (s : Step X) (ss : List (Step X))
    (f : List X → A → Bool) (e : hasBases side (s :: ss) f) (z : X) :
    hasBases side ss (update side s f z) := by
  rw [hasBases] at e
  by_cases eq : s.left = side
  · unfold update
    simp only [eq, ↓reduceIte]
    exact e.1 z
  · unfold update
    simp only [eq, ↓reduceIte]
    exact stable side ss s.samples (fun x => s.weight x z) (fun x t => f (x :: t)) e.1

theorem peel (s : Step X) (f g : X → Bool) (e : ∀ x, f x =
    parity s.basis (fun z => s.weight x z && f z)) :
    parity s.samples (fun x => f x && g x) =
    parity s.basis (fun z => f z && parity s.samples (fun x => s.weight x z && g x)) := by
  simp only [← weightOut]
  rw [swap s.basis s.samples]
  apply pcongr
  intro x _
  rw [e x, Bool.and_comm, ← weightOut]
  apply pcongr
  intro z _
  cases s.weight x z <;> cases f z <;> cases g x <;> rfl


theorem oneTable (s : Step X) (ss : List (Step X)) (f : List X → A → Bool)
    (g : List X → B → Bool) (hf : hasBases true (s :: ss) f)
    (hg : hasBases false (s :: ss) g) (t : List X) (a : A) (b : B) :
    parity s.samples (fun x => f (x :: t) a && g (x :: t) b) =
      parity s.basis (fun z => update true s f z t a && update false s g z t b) := by
  rw [hasBases] at hf hg
  cases e : s.left with
  | true =>
    simp only [update, e, ↓reduceIte, Bool.true_eq_false]
    exact peel s (fun x => f (x :: t) a) (fun x => g (x :: t) b)
      (fun x => hf.2 e x t a)
  | false =>
    simp only [update, e, ↓reduceIte, Bool.false_eq_true]
    have h := peel s (fun x => g (x :: t) b) (fun x => f (x :: t) a)
      (fun x => hg.2 e x t b)
    calc
      _ = parity s.samples (fun x => g (x :: t) b && f (x :: t) a) :=
        pcongr _ fun _ _ => Bool.and_comm _ _
      _ = _ := h.trans (pcongr _ fun _ _ => Bool.and_comm _ _)

def sideValue (side : Bool) :
    List (Step X) → (List X → A → Bool) → List X → A → Bool
  | [], f, _, a => f [] a
  | s :: ss, f, z :: zs, a => sideValue side ss (update side s f z) zs a
  | _ :: _, _, [], _ => false

/-- After contracting every shared argument the two remaining terminal
    vectors occur separately. tupleCount prices their common labels. -/
theorem separate (ss : List (Step X)) (f : List X → A → Bool) (g : List X → B → Bool)
    (hf : hasBases true ss f) (hg : hasBases false ss g) (a : A) (b : B) :
    parity (tuples Step.samples ss) (fun t => f t a && g t b) =
    parity (tuples Step.basis ss)
      (fun z => sideValue true ss f z a && sideValue false ss g z b) := by
  induction ss generalizing f g with
  | nil => rfl
  | cons s ss ih =>
    rw [tupleSum, tupleSum, swap s.samples]
    calc
      _ = parity (tuples Step.samples ss)
          (fun t => parity s.basis
            (fun z => update true s f z t a && update false s g z t b)) :=
        pcongr _ fun t _ => oneTable s ss f g hf hg t a b
      _ = _ := by
        rw [swap (tuples Step.samples ss) s.basis]
        apply pcongr
        intro z _
        exact ih (update true s f z) (update false s g z)
          (remain true s ss f hf z) (remain false s ss g hg z)

#print axioms SparseGrid.tupleCount
#print axioms SparseGrid.separate

end SparseGrid
