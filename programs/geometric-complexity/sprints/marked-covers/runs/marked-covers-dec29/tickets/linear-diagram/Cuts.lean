import Std

/-! A cut estimate for paired columns. Vertices can recur, edges are counted with
multiplicity. A cap is split at a copy of one endpoint, preserving its cost. -/

namespace ThreeRows

variable {V : Type} (f : V → Bool)

def change (x y : V) : Nat := if f x = f y then 0 else 1

def path (a : V) : List V → V → Nat
  | [], b => change f a b
  | x :: xs, b => change f a x + path x xs b

theorem triangle (a x b : V) :
    change f a b ≤ change f a x + change f x b := by
  unfold change
  cases f a <;> cases f x <;> cases f b <;> decide

theorem direct (a : V) (xs : List V) (b : V) :
    change f a b ≤ path f a xs b := by
  induction xs generalizing a with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    rw [path]
    exact Nat.le_trans (triangle f a x b) (Nat.add_le_add_left (ih x) _)

theorem via (a b : V) {xs : List V} {v : V} (hv : v ∈ xs) :
    change f a v + change f v b ≤ path f a xs b := by
  induction xs generalizing a with
  | nil => simp at hv
  | cons x xs ih =>
    rw [path]
    rcases List.mem_cons.mp hv with rfl | h
    · exact Nat.add_le_add_left (direct f v xs b) _
    · have := triangle f a x v
      have := ih x h
      omega

theorem snoc (a b c : V) (xs : List V) :
    path f a (xs ++ [c]) b = path f a xs c + change f c b := by
  induction xs generalizing a with
  | nil => rfl
  | cons x xs ih => simp only [List.cons_append, path, ih, Nat.add_assoc]

theorem flat (a b c : V) (xs : List V) (ha : f a = f c) (hb : f b = f c)
    (h : ∀ x ∈ xs, f x = f c) : path f a xs b = 0 := by
  induction xs generalizing a with
  | nil => simp [path, change, ha, hb]
  | cons x xs ih =>
    have hx := h x (by simp)
    rw [path, ih x hx (fun v hv => h v (List.mem_cons_of_mem _ hv))]
    simp [change, ha, hx]

/-- A visit on both rails must match the color fixed at the ends of one rail.
Otherwise that rail already pays two internal changes, and the two paths via
the top and bottom together pay at least two more. -/
theorem pinned (a b s t : V) (xs ys : List V) (hst : f s = f t)
    {v : V} (hl : v ∈ s :: (xs ++ [t])) (hr : v ∈ ys)
    (h : path f a (s :: (xs ++ [t])) b + path f a ys b ≤ 3) : f v = f s := by
  simp at hl
  rcases hl with rfl | hmid | rfl
  · rfl
  · rw [path, snoc] at h
    have hm := via f s t hmid
    have hy := via f a b hr
    unfold change at h hm hy
    rw [← hst] at h hm
    cases h1 : f s <;> cases h2 : f v <;> try rfl
    all_goals
      cases ha : f a <;> cases hb : f b <;>
        simp [h1, h2, ha, hb] at h hm hy <;> omega
  · exact hst.symm

structure Walk (V : Type) where
  top : V
  bot : V
  left : List V
  right : List V

def Walk.sees (w : Walk V) (v : V) : Prop := v ∈ w.left ∨ v ∈ w.right

def cost (w : Walk V) : Nat :=
  path f w.top w.left w.bot + path f w.top w.right w.bot

theorem small {w : Walk V} (hc : cost f w ≤ 1) {v : V} (hv : w.sees v) :
    f v = f w.top := by
  have h₁ := direct f w.top w.left w.bot
  have h₂ := direct f w.top w.right w.bot
  unfold cost at hc
  rcases hv with h | h <;> have he := via f w.top w.bot h
  all_goals
    unfold change at h₁ h₂ he
    cases ha : f w.top <;> cases hb : f w.bot <;> cases hv : f v <;>
      simp [ha, hb, hv] at h₁ h₂ he ⊢ <;> omega

/-- On a side with a neighbor, the first and last visits meet that neighbor.
Each intermediate visit meets the neighbor or occurs on both columns. -/
def Neighbor (rest : List (Walk V)) (l r : List V) : Prop :=
  ∃ w ∈ rest, ∃ s t xs, l = s :: (xs ++ [t]) ∧ w.sees s ∧ w.sees t ∧
    ∀ v ∈ l, w.sees v ∨ v ∈ r

/-- Orient the columns so the first has a neighbor. The other side either
faces out, or has a neighbor and there is a common (private) visit. -/
def Supported (rest : List (Walk V)) (l r : List V) : Prop :=
  Neighbor rest l r ∧ ((∀ v ∈ r, v ∈ l) ∨
    (Neighbor rest r l ∧ ∃ v ∈ l, v ∈ r))

theorem side {rest : List (Walk V)} (cheap : ∀ w ∈ rest, cost f w ≤ 1)
    {a b : V} {l r : List V} (hn : Neighbor rest l r)
    (h : path f a l b + path f a r b ≤ 3) :
    ∃ c, ∀ v ∈ l, f v = c := by
  obtain ⟨w, hw, s, t, xs, rfl, hs, ht, he⟩ := hn
  have h₁ := small f (cheap w hw) hs
  have h₂ := small f (cheap w hw) ht
  refine ⟨f w.top, ?_⟩
  intro v hv
  rcases he v hv with shared | both
  · exact small f (cheap w hw) shared
  · exact (pinned f a b s t xs r (h₁.trans h₂.symm) hv both h).trans h₁

theorem pair {rest : List (Walk V)} (cheap : ∀ w ∈ rest, cost f w ≤ 1)
    {a b : V} {l r : List V} (hs : Supported rest l r)
    (h : path f a l b + path f a r b ≤ 3) :
    ∃ c, ∀ v, v ∈ l ∨ v ∈ r → f v = c := by
  obtain ⟨c, left⟩ := side f cheap hs.1 h
  refine ⟨c, ?_⟩
  intro v hv
  rcases hv with hl | hr
  · exact left v hl
  · rcases hs.2 with out | ⟨hn, x, xl, xr⟩
    · exact left v (out v hr)
    · rw [Nat.add_comm] at h
      obtain ⟨d, right⟩ := side f cheap hn h
      exact (right v hr).trans ((right x xr).symm.trans (left x xl))

def total (ws : List (Walk V)) : Nat := (ws.map (cost f)).sum

theorem split (pre post : List (Walk V)) (w : Walk V) :
    total f (pre ++ w :: post) = cost f w + total f (pre ++ post) := by
  induction pre with
  | nil => rfl
  | cons x pre ih =>
    change cost f x + total f (pre ++ w :: post) = cost f w + (cost f x + total f (pre ++ post))
    rw [ih, Nat.add_left_comm]

theorem bounded {ws : List (Walk V)} (w : Walk V) (hw : w ∈ ws) :
    cost f w ≤ total f ws := by
  obtain ⟨pre, post, rfl⟩ := List.append_of_mem hw
  rw [split]
  omega

/-- Each pair has cap subdivision colors copied from actual visits.
The remaining walks include the required neighbor or neighbors. -/
def Valid (ws : List (Walk V)) : Prop :=
  ∀ pre w post, ws = pre ++ w :: post →
    w.sees w.top ∧ w.sees w.bot ∧
      (Supported (pre ++ post) w.left w.right ∨ Supported (pre ++ post) w.right w.left)

theorem low {ws : List (Walk V)} (valid : Valid ws) (h : total f ws ≤ 3)
    {w : Walk V} (hw : w ∈ ws) : cost f w = 0 := by
  have mono : ∃ c, ∀ v, w.sees v → f v = c := by
    by_cases hc : cost f w ≤ 1
    · exact ⟨f w.top, fun _ hv => small f hc hv⟩
    obtain ⟨pre, post, eq⟩ := List.append_of_mem hw
    rw [eq, split] at h
    have cheap : ∀ u ∈ pre ++ post, cost f u ≤ 1 := by
      intro u hu
      have := bounded f u hu
      omega
    have hw₃ : cost f w ≤ 3 := by omega
    unfold cost at hw₃
    rcases (valid pre w post eq).2.2 with hl | hr
    · exact pair f cheap hl hw₃
    · rw [Nat.add_comm] at hw₃
      obtain ⟨c, all⟩ := pair f cheap hr hw₃
      exact ⟨c, fun v hv => all v (Or.symm hv)⟩
  obtain ⟨pre, post, eq⟩ := List.append_of_mem hw
  obtain ⟨ht, hb, _⟩ := valid pre w post eq
  obtain ⟨_, all⟩ := mono
  have zero := flat f w.top w.bot w.top
  have hbot := (all _ hb).trans (all _ ht).symm
  unfold cost
  rw [zero w.left rfl hbot (fun v hv => (all v (.inl hv)).trans (all _ ht).symm),
      zero w.right rfl hbot (fun v hv => (all v (.inr hv)).trans (all _ ht).symm)]

theorem sum_zero (ws : List (Walk V)) (h : ∀ w ∈ ws, cost f w = 0) :
    total f ws = 0 := by
  induction ws with
  | nil => rfl
  | cons w ws ih =>
    change cost f w + total f ws = 0
    rw [h w (by simp), ih (fun v hv => h v (List.mem_cons_of_mem _ hv))]

/-- Every nonzero cut has at least four edges. -/
theorem four {ws : List (Walk V)} (valid : Valid ws) (positive : 0 < total f ws) :
    4 ≤ total f ws := by
  by_cases h : total f ws ≤ 3
  · have := sum_zero f ws (fun _ hw => low f valid h hw)
    omega
  · omega

/-! The actual column lists for two rows with one visit per even index.
Disjoint generators in a row commute. All additional repetitions can thus
be put in the middle. Indices of generators start at 1, pairs at 0. -/

structure Plat (V : Type) where
  b : Nat
  gen : V → Nat
  middle : List V
  first : Nat → V
  last : Nat → V

namespace Plat

variable (p : Plat V)

def track (k : Nat) : List V :=
  p.middle.filter (fun v => decide (p.gen v = k ∨ p.gen v = k+1))

def bracket (k : Nat) (l : List V) : List V := p.first k :: (l ++ [p.last k])

def left (j : Nat) : List V :=
  if j = 0 then p.track (2*j) else p.bracket j (p.track (2*j))

def right (j : Nat) : List V :=
  if j+1 = p.b then p.track (2*j+1) else p.bracket (j+1) (p.track (2*j+1))

def walk (j : Nat) : Walk V :=
  let k := if j = 0 then 1 else j
  ⟨p.first k, p.last k, p.left j, p.right j⟩

def walks := (List.range p.b).map p.walk

def Fits : Prop :=
  2 ≤ p.b ∧ (∀ v ∈ p.middle, 1 ≤ p.gen v ∧ p.gen v < 2*p.b) ∧
  ∀ j, 0 < j → j+1 < p.b → ∃ v ∈ p.middle, p.gen v = 2*j+1

theorem internal {v : V} {k : Nat} :
    v ∈ p.track k ↔ v ∈ p.middle ∧ (p.gen v = k ∨ p.gen v = k+1) := by
  simp [track]

theorem onLeft {v : V} {j : Nat} (hv : v ∈ p.track (2*j)) : v ∈ p.left j := by
  unfold left
  split <;> simp [bracket, hv]

theorem onRight {v : V} {j : Nat} (hv : v ∈ p.track (2*j+1)) : v ∈ p.right j := by
  unfold right
  split <;> simp [bracket, hv]

theorem atLeft {rest : List (Walk V)} {j : Nat} (hj : j+1 < p.b)
    (hm : p.walk j ∈ rest) : Neighbor rest (p.left (j+1)) (p.right (j+1)) := by
  have h₁ : (p.walk j).sees (p.first (j+1)) := by
    right
    simp [walk, right, Nat.ne_of_lt hj, bracket]
  have h₂ : (p.walk j).sees (p.last (j+1)) := by
    right
    simp [walk, right, Nat.ne_of_lt hj, bracket]
  refine ⟨p.walk j, hm, p.first (j+1), p.last (j+1), p.track (2*(j+1)),
    by simp [left, bracket], h₁, h₂, ?_⟩
  intro v hv
  simp [left, bracket, internal] at hv
  rcases hv with rfl | ⟨hv, h | h⟩ | rfl
  · exact .inl h₁
  · exact .inl (.inr (p.onRight ((p.internal).mpr ⟨hv, by omega⟩)))
  · exact .inr (p.onRight ((p.internal).mpr ⟨hv, by omega⟩))
  · exact .inl h₂

theorem atRight {rest : List (Walk V)} {j : Nat} (hj : j+1 < p.b)
    (hm : p.walk (j+1) ∈ rest) : Neighbor rest (p.right j) (p.left j) := by
  have h₁ : (p.walk (j+1)).sees (p.first (j+1)) := by
    left
    simp [walk, left, bracket]
  have h₂ : (p.walk (j+1)).sees (p.last (j+1)) := by
    left
    simp [walk, left, bracket]
  refine ⟨p.walk (j+1), hm, p.first (j+1), p.last (j+1), p.track (2*j+1),
    by simp [right, Nat.ne_of_lt hj, bracket], h₁, h₂, ?_⟩
  intro v hv
  simp [right, Nat.ne_of_lt hj, bracket, internal] at hv
  rcases hv with rfl | ⟨hv, h | h⟩ | rfl
  · exact .inl h₁
  · exact .inr (p.onLeft ((p.internal).mpr ⟨hv, by omega⟩))
  · exact .inl (.inl (p.onLeft (j := j+1) ((p.internal).mpr ⟨hv, by omega⟩)))
  · exact .inl h₂

theorem locate {pre post : List (Walk V)} {w : Walk V} (eq : p.walks = pre ++ w :: post) :
    ∃ j < p.b, w = p.walk j ∧ ∀ i < p.b, i ≠ j → p.walk i ∈ pre ++ post := by
  have h := congrArg List.length eq
  simp [walks] at h
  have get (i : Nat) (hi : i < p.b) : (pre ++ w :: post)[i]? = some (p.walk i) := by
    rw [← eq, walks, List.getElem?_map, List.getElem?_range hi]
    rfl
  refine ⟨pre.length, by omega, ?_, ?_⟩
  · have := get pre.length (by omega)
    rw [List.getElem?_append_right (Nat.le_refl _)] at this
    simpa using this
  · intro i hi hn
    have hh := get i hi
    rw [List.mem_append]
    by_cases he : i < pre.length
    · rw [List.getElem?_append_left he] at hh
      exact .inl (List.mem_iff_getElem?.mpr ⟨i, hh⟩)
    · rw [List.getElem?_append_right (by omega),
          show i - pre.length = (i - pre.length - 1) + 1 by omega,
          List.getElem?_cons_succ] at hh
      exact .inr (List.mem_iff_getElem?.mpr ⟨_, hh⟩)

theorem valid (fit : p.Fits) : Valid p.walks := by
  intro pre w post eq
  obtain ⟨j, hj, rfl, mem⟩ := p.locate eq
  obtain ⟨hb, bounds, odd⟩ := fit
  cases j with
  | zero =>
    have hn : 0+1 ≠ p.b := by omega
    refine ⟨.inr ?_, .inr ?_, .inr ⟨p.atRight (by omega) (mem _ (by omega) (by omega)), .inl ?_⟩⟩
    · simp [walk, right, hn, bracket]
    · simp [walk, right, hn, bracket]
    · intro v hv
      simp [walk, left, internal] at hv
      have := bounds v hv.1
      exact p.onRight (j := 0) (p.internal.mpr ⟨hv.1, by omega⟩)
  | succ j =>
    refine ⟨.inl ?_, .inl ?_, .inl ⟨p.atLeft hj (mem _ (by omega) (by omega)), ?_⟩⟩
    · simp [walk, left, bracket]
    · simp [walk, left, bracket]
    · by_cases he : j+1+1 = p.b
      · left
        intro v hv
        simp [walk, right, he, internal] at hv
        have := bounds v hv.1
        exact p.onLeft (j := j+1) (p.internal.mpr ⟨hv.1, by omega⟩)
      · obtain ⟨v, hv, hv'⟩ := odd (j+1) (by omega) (by omega)
        exact .inr ⟨p.atRight (j := j+1) (by omega) (mem _ (by omega) (by omega)), v,
          p.onLeft (j := j+1) (p.internal.mpr ⟨hv, .inr hv'⟩),
          p.onRight (j := j+1) (p.internal.mpr ⟨hv, .inl hv'⟩)⟩

theorem cut_bound (fit : p.Fits) (positive : 0 < total f p.walks) :
    4 ≤ total f p.walks := four f (p.valid fit) positive

end Plat

#print axioms ThreeRows.pinned
#print axioms ThreeRows.four
#print axioms ThreeRows.Plat.cut_bound

end ThreeRows
