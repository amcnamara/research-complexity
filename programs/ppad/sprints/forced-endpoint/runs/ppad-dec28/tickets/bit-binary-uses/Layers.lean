import Choice

namespace TwoUses
open HiddenRows Finset

abbrev Pair := Nat × Nat

structure Cell where
  row : Nat
  left : Nat
  right : Nat

def Ready (k n b t : Nat) (l : Log) (ps : List Pair) :=
  ∀ z ∈ ps, Good k n b t l z.1 ∧ Good k n b t l z.2

/-- Place two taps per live row, in the supplied order, using a single set
    of unavailable names and recording exactly the new set. -/
inductive Place (k n : Nat) (l : Log) :
    Finset Nat → List Pair → List Cell → Finset Nat → Prop
  | nil (u) : Place k n l u [] [] u
  | cons {u v : Finset Nat} {i a c : Nat} {p : Pair} {ps : List Pair} {rs : List Cell}
      (ri : i < n) (free : i ∉ u) (light : cost i l ≤ k)
      (ra : a < n) (fa : a ∉ insert i u) (ma : Fits l i p.1 a)
      (rc : c < n) (fc : c ∉ insert a (insert i u)) (mc : Fits l i p.2 c)
      (more : Place k n l (insert c (insert a (insert i u))) ps rs v) :
      Place k n l u (p::ps) (⟨i,a,c⟩::rs) v

theorem placeList {k n b t : Nat} (s : Scale k n b t)
    (l qs : Log) (budget : l.length ≤ k*b) (len : qs.length ≤ b)
    (ps : List Pair) (ready : Ready k n b t l ps)
    (u : Finset Nat) (room : u.card + 3*ps.length ≤ t) :
    ∃ rs v, Place k n (qs ++ l) u ps rs v ∧ rs.length = ps.length ∧
      v.card ≤ u.card + 3*ps.length ∧ ∀ x ∈ rs, Good k n b t (qs ++ l) x.row := by
  induction ps generalizing u with
  | nil => exact ⟨[],u,.nil u,rfl,by simp,by simp⟩
  | cons p ps ih =>
    obtain ⟨hp,hq⟩ := ready p (by simp)
    simp only [List.length_cons] at room ⊢
    obtain ⟨i,ri,free,li,good,left,right⟩ :=
      pickRow s l qs budget len _ _ hp hq u (by omega)
    have h₁ := card_insert_le i u
    obtain ⟨a,ra,fa,ma⟩ := spare left (insert i u) (by omega)
    have h₂ := card_insert_le a (insert i u)
    obtain ⟨c,rc,fc,mc⟩ := spare right (insert a (insert i u)) (by omega)
    have h₃ := card_insert_le c (insert a (insert i u))
    have rest : Ready k n b t l ps := fun z hz => ready z (List.mem_cons_of_mem _ hz)
    obtain ⟨rs,v,made,size,bound,later⟩ := ih rest (insert c (insert a (insert i u))) (by omega)
    refine ⟨⟨i,a,c⟩::rs,v,.cons ri free li ra fa ma rc fc mc made,by simp [size],by omega,?_⟩
    intro x hx
    rcases List.mem_cons.mp hx with rfl | h
    · exact good
    · exact later x h

/-- Adjacent taps, with a singleton giving a repeated target for the
    final guard selection. -/
def adjacent (rs : List Cell) : List Pair :=
  let xs := rs.map Cell.row
  if xs.length = 1 then xs.zip xs else xs.zip xs.tail

theorem adjacentReady {k n b t : Nat} (l : Log) (rs : List Cell)
    (good : ∀ x ∈ rs, Good k n b t l x.row) :
    Ready k n b t l (adjacent rs) := by
  let xs := rs.map Cell.row
  have member : ∀ i ∈ xs, Good k n b t l i := by
    intro i hi
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hi
    exact good x hx
  intro p hp
  change p ∈ (if xs.length = 1 then xs.zip xs else xs.zip xs.tail) at hp
  split at hp
  · exact ⟨member _ (List.of_mem_zip hp).1, member _ (List.of_mem_zip hp).2⟩
  · exact ⟨member _ (List.of_mem_zip hp).1, member _ (List.mem_of_mem_tail (List.of_mem_zip hp).2)⟩

theorem adjacentSize (rs : List Cell) (r : Nat) (len : rs.length = r+1) :
    (adjacent rs).length = max 1 r := by
  simp only [adjacent,List.length_map,len]
  split <;> simp only [List.length_zip,List.length_map,List.length_tail,len] <;> omega

/-- At round zero one target remains. Only a single tap is needed then.
    Otherwise the entire layer is chosen before an arbitrary adaptive block
    can be recorded. The block can depend on the actual chosen entries. -/
def Game (k n b : Nat) : Nat → List Pair → Finset Nat → Log → Log → Prop
  | 0, ps, u, l, qs =>
    ∃ p g a, ps = [p] ∧ g < n ∧ g ∉ u ∧ cost g (qs ++ l) ≤ k ∧
      a < n ∧ a ∉ insert g u ∧ Fits (qs ++ l) g p.1 a
  | r+1, ps, u, l, qs =>
    ∃ rs v, Place k n (qs ++ l) u ps rs v ∧ rs.length = r+1 ∧
      ∀ block : Log, block.length ≤ b → Game k n b r (adjacent rs) v (qs ++ l) block

theorem schedule {k n b t : Nat} (s : Scale k n b t)
    (r : Nat) (ps : List Pair) (u : Finset Nat) (l qs : Log)
    (shape : ps.length = max 1 r) (remain : r ≤ k)
    (ready : Ready k n b t l ps) (len : qs.length ≤ b)
    (budget : (qs ++ l).length + r*b ≤ k*b)
    (stock : u.card + 3*r*k + 3 ≤ t) : Game k n b r ps u l qs := by
  induction r generalizing ps u l qs with
  | zero =>
    obtain ⟨p,rfl⟩ := List.length_eq_one_iff.mp (show ps.length = 1 from shape)
    obtain ⟨hp,hq⟩ := ready p (by simp)
    rw [List.length_append] at budget
    obtain ⟨g,rg,fg,lg,_,big,_⟩ := pickRow s l qs (by omega) len _ _ hp hq u (by omega)
    have ins := card_insert_le g u
    obtain ⟨a,ra,fa,ma⟩ := spare big (insert g u) (by omega)
    exact ⟨p,g,a,rfl,rg,fg,lg,ra,fa,ma⟩
  | succ r ih =>
    have sl : ps.length = r+1 := by omega
    have step := Nat.mul_le_mul_left 3 remain
    have split : 3*(r+1)*k = 3*r*k+3*k := by ring
    have previous : l.length ≤ k*b := by rw [List.length_append] at budget; omega
    obtain ⟨rs,v,made,size,bound,later⟩ := placeList s l qs previous len ps ready u (by omega)
    have rl := size.trans sl
    refine ⟨rs,v,made,rl,?_⟩
    intro block hblock
    refine ih _ v (qs ++ l) block (adjacentSize rs _ rl) (by omega)
      (adjacentReady _ _ later) hblock ?_ (by omega)
    rw [List.length_append]
    rw [Nat.succ_mul] at budget
    omega

/-- The first pairs stand for arbitrary public clock reads, which have
    no previous masks to match. -/
theorem start {k n b t : Nat} (s : Scale k n b t) (hk : 1 ≤ k)
    (seeds : List Pair) (len : seeds.length = k) :
    Game k n b k seeds ∅ [] [] := by
  have good : ∀ p, Good k n b t [] p := by
    intro p
    have h := s.rows
    have r := s.room
    have y := s.pos
    have eq : ∀ i, cls n [] i p = range n := by simp [cls,code]
    simp [Good,exceptions,eq,show ¬ n ≤ t by omega]
  refine schedule s _ _ _ _ _ (by omega) le_rfl (fun z _ => ⟨good _, good _⟩)
    (by simp) (by simp) ?_
  simpa [Nat.mul_assoc] using s.spare

theorem allScales {k : Nat} (hk : 1 ≤ k) (seeds : List Pair) (len : seeds.length = k) :
    Game k (256*(2^k)^4) (32*(2^k)^4) k seeds ∅ [] [] :=
  start (parameters hk) hk _ len

#print axioms placeList
#print axioms schedule
#print axioms allScales
end TwoUses
