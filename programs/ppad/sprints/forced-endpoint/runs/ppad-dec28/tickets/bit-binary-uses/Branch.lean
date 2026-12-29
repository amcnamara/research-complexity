import History

namespace TwoUses
open HiddenRows Finset

/-- The graph layout has no log constraints. -/
theorem forgetTests {k n : Nat} {l : Log} {u v : Finset Nat}
    {ps : List Pair} {rs : List Cell} (layer : Place k n l u ps rs v) :
    Place k n [] u ps rs v := by
  induction layer with
  | nil => exact .nil _
  | cons ri free _ ra fa _ rc fc _ _ ih =>
    exact .cons ri free (by simp [cost]) ra fa (by simp [Fits]) rc fc (by simp [Fits]) ih

/-- Two completed tap books with identical data and a single changed guard.
    Each layer reads the preceding adjacent pairs, starting at the public seeds. -/
def Built (k n : Nat) : Nat → List Pair → Finset Nat → Book → Book → Book → Prop
  | 0, ps, u, w, long, short =>
      ∃ p g a, ps = [p] ∧ g < n ∧ g ∉ u ∧ a < n ∧ a ∉ insert g u ∧
        w g = .blank ∧ long = w ∧ short = put w g (.guard (p.1,a))
  | r+1, ps, u, w, long, short =>
      ∃ rs v, Place k n [] u ps rs v ∧ rs.length = r+1 ∧
        Built k n r (adjacent rs) v (writeLayer ps rs w) long short

theorem common {k n b r : Nat} {ps : List Pair} {u : Finset Nat} {l qs : Log}
    {tree : Tree} {h : History} {w : Book}
    (game : Game k n b r ps u l qs) (free : Free u w)
    (play : Plays k tree w h) (eq : logOf h = qs ++ l) :
    ∃ long short t, Built k n r ps u w long short ∧
      Plays k tree long t ∧ Plays k tree short t ∧ t.length = h.length+r*b := by
  induction r generalizing ps u l qs h w with
  | zero =>
    obtain ⟨p,g,a,one,rg,fg,light,ra,fa,matchCol⟩ := game
    rw [← eq] at light matchCol
    refine ⟨w,put w g (.guard (p.1,a)),h,
      ⟨p,g,a,one,rg,fg,ra,fa,free g fg,rfl,rfl⟩,play,?_,by simp⟩
    apply replay play
    apply newRecord _ (free g fg) light
    intro q hq row
    simp [bits,tap,matchCol q hq row]
  | succ r ih =>
    obtain ⟨rs,v,layer,shape,next⟩ := game
    rw [← eq] at layer
    obtain ⟨free',ok⟩ := records layer free play
    obtain ⟨h',block,path,size,log,len⟩ := playMore ok b
    rw [eq] at log
    obtain ⟨x,y,t,doneL,left,right,endLen⟩ := ih (next block len.le) free' path log
    refine ⟨x,y,t,⟨rs,v,forgetTests layer,shape,doneL⟩,left,right,?_⟩
    rw [Nat.succ_mul]
    omega

theorem branch {k : Nat} (hk : 1 ≤ k) (seeds : List Pair)
    (len : seeds.length = k) (tree : Tree) :
    ∃ long short t, Built k (256*(2^k)^4) k seeds ∅ (fun _ => .blank) long short ∧
      Plays k tree long t ∧ Plays k tree short t ∧ t.length = k*(32*(2^k)^4) := by
  have f : Free ∅ (fun _ => .blank) := fun _ _ => rfl
  simpa using common (tree := tree) (allScales hk seeds len) f .nil rfl

/-- Larger row counts at the same height allow the same number of blocks. -/
theorem wider {k b : Nat} (hk : 1 ≤ k) (hb : 32*(2^k)^4 ≤ b) :
    Scale k (8*b) b (8*(2^k)^2) := by
  have base := parameters hk
  have col : (8*(2^k)^2 * 2^k)*8 ≤ 32*(2^k)^4 := by
    apply Nat.le_of_mul_le_mul_right _ base.pos
    exact le_trans (le_of_eq (by ring)) base.sparse
  refine ⟨rfl,base.spare,le_trans base.room hb,?_,lt_of_lt_of_le base.pos hb⟩
  exact le_trans (le_of_eq (by ring)) (Nat.mul_le_mul_right b (le_trans col hb))

theorem wideBranch {k b : Nat} (hk : 1 ≤ k) (hb : 32*(2^k)^4 ≤ b)
    (seeds : List Pair) (len : seeds.length = k) (tree : Tree) :
    ∃ long short t, Built k (8*b) k seeds ∅ (fun _ => .blank) long short ∧
      Plays k tree long t ∧ Plays k tree short t ∧ t.length = k*b := by
  have f : Free ∅ (fun _ => .blank) := fun _ _ => rfl
  simpa using common (tree := tree) (start (wider hk hb) hk seeds len) f .nil rfl

#print axioms wideBranch
#print axioms forgetTests
#print axioms common
#print axioms branch
end TwoUses
