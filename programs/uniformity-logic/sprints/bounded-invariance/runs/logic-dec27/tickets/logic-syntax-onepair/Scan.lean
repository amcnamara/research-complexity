import Std

/- Model a row by prefix sums. Index zero is the initial height.
   Use integers for differences and natural numbers for tick indices. -/
namespace OnePair

def sign (a : Int) : Prop := a = 1 ∨ a = -1

structure Strict (d : Nat) (S : Nat → Int) : Prop where
  start : S 0 = 0
  step : ∀ i, i < d → sign (S (i+1) - S i)
  front : ∀ i, 0 < i → i ≤ d → 0 < S i
  back : ∀ i, i < d → 0 < S d - S i

def Guard (d : Nat) (S : Nat → Int) : Prop :=
  (∀ i, 3 ≤ i → i ≤ d → 3 ≤ S i) ∧
  (∀ i, i+3 ≤ d → 3 ≤ S d - S i)

def height (d : Nat) (S : Nat → Int) (k : Nat) : Int :=
  if k ≤ d then S k else S d - S (k-d)

variable {d : Nat} {S : Nat → Int}

theorem frontHeight (h : Strict d S) (i : Nat) (hi : i ≤ d) : S i ≤ i := by
  induction i with
  | zero => simp [h.start]
  | succ i ih =>
    have step := h.step i hi
    have prev := ih (by omega)
    unfold sign at step
    omega

theorem complement (h : Strict d S) (i : Nat) :
    height d S (d+i) = S d - S i := by
  cases i with
  | zero => simp [height, h.start]
  | succ i =>
    rw [height, if_neg (by omega), Nat.add_sub_cancel_left]

theorem firstReturn (h : Strict d S) :
    height d S 0 = 0 ∧ height d S (2*d) = 0 ∧
    ∀ k, 0 < k → k < 2*d → 0 < height d S k ∧ height d S k ≤ d := by
  refine ⟨by simp [height, h.start], ?_, ?_⟩
  · rw [Nat.two_mul, complement h, Int.sub_self]
  intro k lo hi
  unfold height
  split
  · rename_i le
    have := h.front k lo le
    have := frontHeight h k le
    omega
  · have := h.back (k-d) (by omega)
    have := h.front (k-d) (by omega) (by omega)
    have := frontHeight h d (by omega)
    omega

theorem guardReadout (h : Strict d S) :
    Guard d S ↔ ∀ i, 3 ≤ i → i+3 ≤ 2*d → 3 ≤ height d S i := by
  constructor
  · intro g i lo hi
    unfold height
    split
    · exact g.1 i lo (by omega)
    · exact g.2 (i-d) (by omega)
  intro readout
  constructor
  · intro i lo hi
    simpa [height, hi] using readout i lo (by omega)
  · intro i hi
    rw [← complement h i]
    exact readout (d+i) (by omega) (by omega)

def stream (d : Nat) (S : Nat → Int) (i : Nat) : Int :=
  if i < d then S (i+1) - S i else S (i-d) - S (i-d+1)

theorem increment (h : Strict d S) (i : Nat) (hi : i < 2*d) :
    sign (stream d S i) ∧
    height d S (i+1) = height d S i + stream d S i := by
  by_cases a : i < d
  · simp only [stream, if_pos a, height, if_pos (show i+1 ≤ d by omega),
      if_pos (show i ≤ d by omega)]
    exact ⟨h.step i a, by omega⟩
  obtain ⟨j, hj, rfl⟩ : ∃ j, j < d ∧ i = d+j := ⟨i-d, by omega, by omega⟩
  rw [Nat.add_assoc, complement h, complement h, stream, if_neg (by omega),
      Nat.add_sub_cancel_left]
  have step := h.step j hj
  unfold sign at *
  omega

/- Check the read-only queue after the substitution ends. The input
   begins at the original trailer. A successful tick verifies its append
   at distance d. The controller reads unedited front bits from tick d. -/
theorem queue (input used : Nat → Int)
    (first : ∀ i, i < d → used i = S (i+1) - S i)
    (unchanged : ∀ i, d ≤ i → i < 2*d → used i = input i)
    (append : ∀ i, i < 2*d → input (d+i) = -used i) :
    (∀ i, i < 2*d → used i = stream d S i) ∧
    (∀ j, j < d → input (2*d+j) = S (j+1) - S j) := by
  have second (j : Nat) (hj : j < d) : used (d+j) = S j - S (j+1) := by
    rw [unchanged _ (by omega) (by omega), append _ (by omega), first j hj]
    omega
  constructor
  · intro i hi
    unfold stream
    split
    · exact first i (by omega)
    · have e := second (i-d) (by omega)
      rwa [show d+(i-d)=i by omega] at e
  · intro j hj
    rw [show 2*d+j=d+(d+j) by omega, append _ (by omega), second j hj]
    omega


/- Changing sign j shifts precisely the sums at indices at least j. -/
def edit (S : Nat → Int) (j : Nat) (delta : Int) (i : Nat) :=
  if i < j then S i else S i + delta

theorem editSteps (h : Strict d S) {j : Nat} {delta : Int}
    (flip : ∀ i, i+1 = j → S (i+1) - S i + delta = -(S (i+1) - S i)) :
    ∀ i, i < d → sign (edit S j delta (i+1) - edit S j delta i) := by
  intro i hi
  have step := h.step i hi
  have : i+1 = j → S (i+1) - S i + delta = -(S (i+1) - S i) := flip i
  unfold sign at *
  unfold edit
  split <;> split <;> omega

theorem child (h : Strict d S) (g : Guard d S)
    {j : Nat} (left : 3 ≤ j) (right : j+2 ≤ d)
    (plus : S j - S (j-1) = 1) : Strict d (edit S j (-2)) := by
  constructor
  · simp [edit, h.start, show 0 < j by omega]
  · apply editSteps h
    intro i hi
    rw [hi, show i = j-1 by omega]
    omega
  · intro i lo hi
    unfold edit
    split
    · exact h.front i lo hi
    · have := g.1 i (by omega) hi
      omega
  · intro i hi
    unfold edit
    rw [if_neg (show ¬d < j by omega)]
    split
    · have := g.2 i (by omega)
      omega
    · have := h.back i hi
      omega

theorem erase (h : Strict d S) (g : Guard d S)
    {j : Nat} (left : 0 < j) (right : j ≤ d)
    (minus : S j - S (j-1) = -1) :
    Strict d (edit S j 2) ∧ Guard d (edit S j 2) := by
  have improve (i : Nat) : S i ≤ edit S j 2 i := by
    unfold edit
    split <;> omega
  have back (i : Nat) : S d - S i ≤ edit S j 2 d - edit S j 2 i := by
    unfold edit
    split <;> split <;> omega
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ?_, ?_⟩
  · simp [edit, left, h.start]
  · apply editSteps h
    intro i hi
    rw [hi, show i = j-1 by omega]
    omega
  · exact fun i lo hi => Int.lt_of_lt_of_le (h.front i lo hi) (improve i)
  · exact fun i hi => Int.lt_of_lt_of_le (h.back i hi) (back i)
  · exact fun i lo hi => Int.le_trans (g.1 i lo hi) (improve i)
  · exact fun i hi => Int.le_trans (g.2 i hi) (back i)


/- The front and leader advance one in the first instruction and zero
   in the optional second instruction. Only the middle moves are listed. -/
structure Moves where
  next : Int
  first : Int
  extra : Int

def control (H : Int) := if H ≤ 3 then H else 3
def lag (H : Int) := if H ≤ 3 then 0 else H - 3

theorem shape (H : Int) :
    (H ≤ 3 ∧ control H = H ∧ lag H = 0) ∨
    (3 < H ∧ control H = 3 ∧ lag H = H - 3) := by
  by_cases low : H ≤ 3
  · exact .inl ⟨low, if_pos low, if_pos low⟩
  · exact .inr ⟨by omega, if_neg low, if_neg low⟩

def moves (c : Int) (same : Bool) (a : Int) : Moves :=
  if a = 1 then
    if c < 3 then ⟨c+1, 1, 0⟩ else ⟨3, 1, 1⟩
  else
    if same then ⟨c-1, 1, 0⟩ else ⟨3, 0, 0⟩

theorem localMove {H a t : Int} (step : sign a) (lo : 0 ≤ H)
    (nextLo : 0 ≤ H + a) :
    let p := t + lag H
    let m := moves (control H) (decide (t = p)) a
    (0 ≤ control H ∧ control H ≤ 3) ∧
    (a = -1 → t = p → 0 < control H) ∧
    (m.first = 0 ∨ m.first = 1) ∧ (m.extra = 0 ∨ m.extra = 1) ∧
    (m.extra = 1 → m.first = 1) ∧
    m.next = control (H+a) ∧
    p + m.first + m.extra = t + 1 + lag (H+a) := by
  dsimp only [moves]
  unfold sign at step
  have old := shape H
  have new := shape (H+a)
  split <;> split <;> simp only [decide_eq_true_eq, or_true, true_or, true_and,
    imp_true_iff] at * <;>
    rcases old with ⟨_, _, _⟩ | ⟨_, _, _⟩ <;>
    rcases new with ⟨_, _, _⟩ | ⟨_, _, _⟩ <;> omega

def sensor (t H : Int) := decide (t = t + lag H)

theorem physicalTick (h : Strict d S) (t : Int) (i : Nat) (hi : i < 2*d) :
    let H := height d S i
    let J := height d S (i+1)
    let p := t + lag H
    let l := t + (d : Int)
    let m := moves (control H) (sensor t H) (stream d S i)
    t ≤ p ∧ p ≤ l ∧
    t + 1 ≤ p + m.first ∧ p + m.first ≤ l + 1 ∧
    (m.extra = 1 → p + m.first < l + 1) ∧
    p + m.first + m.extra = t + 1 + lag J ∧
    t + 1 ≤ t + 1 + lag J ∧ t + 1 + lag J ≤ l + 1 ∧
    m.next = control J ∧ (m.next = 0 ↔ i+1 = 2*d) ∧
    (m.next = 0 → p + m.first + m.extra = t + 1) := by
  obtain ⟨init, last, interior⟩ := firstReturn h
  have before : 0 ≤ height d S i ∧ height d S i ≤ d := by
    by_cases z : i = 0
    · rw [z, init]
      omega
    · have := interior i (by omega) hi
      omega
  have after : 0 ≤ height d S (i+1) ∧ height d S (i+1) ≤ d ∧
      (height d S (i+1) = 0 ↔ i+1 = 2*d) := by
    by_cases z : i+1 = 2*d
    · rw [z, last]
      omega
    · have := interior (i+1) (by omega) (by omega)
      omega
  obtain ⟨a, relation⟩ := increment h i hi
  have result := localMove (t := t) a before.1 (by omega)
  rw [← relation] at result
  have old := shape (height d S i)
  have new := shape (height d S (i+1))
  dsimp only [sensor] at result ⊢
  rcases old with ⟨_, _, _⟩ | ⟨_, _, _⟩ <;>
    rcases new with ⟨_, _, _⟩ | ⟨_, _, _⟩ <;> omega

#print axioms firstReturn
#print axioms guardReadout
#print axioms queue
#print axioms child
#print axioms erase
#print axioms physicalTick

end OnePair
